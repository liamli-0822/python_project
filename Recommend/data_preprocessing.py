import pandas as pd
import numpy as np
from sklearn.preprocessing import LabelEncoder, MinMaxScaler
from sklearn.feature_extraction.text import TfidfVectorizer


def clean_numeric_string(x):
    """清理数值型字符串"""
    if pd.isna(x) or not isinstance(x, str):
        return '0'
    # 移除所有非数字字符
    return ''.join(filter(str.isdigit, str(x))) or '0'


def load_and_preprocess_data(file_path='tourist_.csv'):
    """
    加载并预处理旅游数据
    参数:
        file_path: CSV文件路径
    返回:
        处理后的数据框
    """
    try:
        # 读取数据
        df = pd.read_csv(file_path, encoding='utf-8')
    except UnicodeDecodeError:
        # 如果UTF-8失败，尝试GBK编码
        df = pd.read_csv(file_path, encoding='gbk')

    # 处理缺失值
    df = df.fillna('')
    # 如果数据很大，跑不动可以随机取 500条
    df = df.sample(n=5000, random_state=42)  # random_state 保证可复现

    # 转换数值型特征
    try:
        # 评论数处理
        df['comment'] = df['comment'].apply(clean_numeric_string).astype(float)

        # 去过人数处理
        df['have_been'] = df['have_been'].apply(clean_numeric_string).astype(float)

        # 评分处理
        df['star'] = pd.to_numeric(df['star'], errors='coerce').fillna(0)

        # 攻略数处理
        df['strategy'] = df['strategy'].apply(clean_numeric_string).astype(float)

    except Exception as e:
        print(f"数值转换出错: {str(e)}")
        print("使用默认值0替代")
        numeric_columns = ['comment', 'have_been', 'star', 'strategy']
        for col in numeric_columns:
            if col in df.columns:
                df[col] = 0

    # 标准化数值特征
    scaler = MinMaxScaler()
    numeric_features = ['comment', 'have_been', 'star', 'strategy']
    df[numeric_features] = scaler.fit_transform(df[numeric_features])

    # 处理标签特征
    if 'tag' in df.columns:
        df['tag'] = df['tag'].fillna('')
        try:
            tfidf = TfidfVectorizer(max_features=100)  # 限制特征数量
            tag_features = tfidf.fit_transform(df['tag'])
            tag_features_df = pd.DataFrame(
                tag_features.toarray(),
                columns=[f'tag_feature_{i}' for i in range(tag_features.shape[1])]
            )

            # 合并特征
            df = pd.concat([df, tag_features_df], axis=1)
        except Exception as e:
            print(f"标签处理出错: {str(e)}")
            print("跳过标签特征提取")

    # 处理分类特征
    categorical_features = ['city', 'provinces']
    for feature in categorical_features:
        if feature in df.columns:
            le = LabelEncoder()
            df[f'{feature}_encoded'] = le.fit_transform(df[feature].astype(str))

    return df


def create_user_item_matrix(df):
    """
    创建用户-景点交互矩阵（基于评分和访问数据）
    """
    # 这里我们模拟用户数据，实际应用中应该使用真实的用户访问数据
    n_users = 1000
    n_items = len(df)

    # 创建随机交互矩阵，使用景点的评分作为权重
    np.random.seed(42)
    interaction_matrix = np.zeros((n_users, n_items))

    # 根据景点的评分和访问人数生成更真实的交互概率
    visit_prob = df['have_been'].values / df['have_been'].max()
    rating_prob = df['star'].values / 5.0

    # 结合访问概率和评分概率
    interaction_prob = (visit_prob + rating_prob) / 2

    for user_id in range(n_users):
        # 为每个用户随机选择要访问的景点
        n_interactions = np.random.randint(5, 20)
        item_indices = np.random.choice(
            n_items,
            size=n_interactions,
            p=interaction_prob / interaction_prob.sum()
        )

        # 生成评分（1-5分）
        ratings = np.random.normal(rating_prob[item_indices] * 5, 0.5)
        ratings = np.clip(ratings, 1, 5)

        interaction_matrix[user_id, item_indices] = ratings

    return interaction_matrix


if __name__ == "__main__":
    # 测试数据预处理
    df = load_and_preprocess_data()
    print("数据预处理完成！")
    print(f"处理后的特征数量: {df.shape[1]}")
    print("\n数据预览:")
    print(df.head())
