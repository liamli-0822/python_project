from data_preprocessing import load_and_preprocess_data, create_user_item_matrix
from models import ContentBasedRecommender, CollaborativeFiltering, HybridRecommender
from evaluate import evaluate_model
import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
import gc


def create_sparse_ratings(interaction_matrix, batch_size=1000):
    """
    以批处理方式创建稀疏评分数据
    """
    n_users, n_items = interaction_matrix.shape
    ratings_data = []

    for user_id in range(n_users):
        # 获取该用户的非零评分
        item_ratings = interaction_matrix[user_id]
        nonzero_items = np.nonzero(item_ratings)[0]

        if len(nonzero_items) > 0:
            user_ratings = [
                (user_id, item_id, item_ratings[item_id])
                for item_id in nonzero_items
            ]
            ratings_data.extend(user_ratings)

        # 每处理一定数量的用户就清理内存
        if user_id % batch_size == 0:
            gc.collect()

    # 创建数据框
    ratings_df = pd.DataFrame(
        ratings_data,
        columns=['user_id', 'item_id', 'rating']
    )
    return ratings_df


def main(province):
    # 1. 加载和预处理数据
    print("正在加载和预处理数据...")
    df = load_and_preprocess_data(file_path=f'../Data/{province}/tourist_.csv')

    # 2. 准备特征数据
    print("\n准备特征数据...")
    numeric_features = df.select_dtypes(include=[np.number])

    # 3. 创建用户-景点交互矩阵
    print("\n创建用户-景点交互矩阵...")
    interaction_matrix = create_user_item_matrix(df)

    # 4. 划分训练集和测试集
    X_train, X_test, y_train, y_test = train_test_split(
        interaction_matrix, interaction_matrix,
        test_size=0.2, random_state=42
    )

    # 5. 训练和评估内容基础推荐系统
    print("\n训练内容基础推荐系统...")
    content_recommender = ContentBasedRecommender(batch_size=1000)
    content_recommender.fit(numeric_features)

    # 清理内存
    gc.collect()

    # 6. 训练和评估协同过滤推荐系统
    print("\n训练协同过滤推荐系统...")
    cf_recommender = CollaborativeFiltering(n_factors=50, n_epochs=10)

    # 使用优化的方式创建评分数据
    print("创建评分数据...")
    ratings_df = create_sparse_ratings(interaction_matrix)
    print(f"评分数据大小: {len(ratings_df)}")

    # 训练协同过滤模型
    print("训练协同过滤模型...")
    cf_recommender.fit(ratings_df)

    # 清理内存
    del ratings_df
    gc.collect()

    # 7. 训练和评估混合推荐系统
    print("\n训练混合推荐系统...")
    hybrid_recommender = HybridRecommender(
        n_estimators=50,
        max_depth=10,
        batch_size=1000
    )
    hybrid_recommender.fit(interaction_matrix, numeric_features.values)

    # 8. 评估所有模型
    models = {
        '内容基础推荐': content_recommender,
        '协同过滤推荐': cf_recommender,
        '混合推荐': hybrid_recommender
    }

    results = {}
    for name, model in models.items():
        print(f"\n评估 {name}...")
        try:
            results[name] = evaluate_model(model, X_test, y_test)
        except Exception as e:
            print(f"评估 {name} 时出错: {str(e)}")
            continue

    # 9. 打印评估结果
    print("\n模型评估结果:")
    for model_name, metrics in results.items():
        print(f"\n{model_name}:")
        for metric_name, value in metrics.items():
            print(f"{metric_name}: {value:.4f}")

    # 10. 示例推荐
    print("\n示例推荐:")
    # 为第一个景点推荐相似的景点
    # 景点id 也就是所在的行数 索引： 134
    attractions_id  = 1
    similar_items = content_recommender.recommend(attractions_id, n_recommendations=5)
    print("\n推荐结果:")
    print(f"与景点 {df.iloc[attractions_id]['name']} 相似的景点:")
    for item_id in similar_items:
        print(f"- {df.iloc[item_id]['name']}")


if __name__ == "__main__":
    main(province="山东省")
