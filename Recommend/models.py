import numpy as np
from sklearn.metrics.pairwise import cosine_similarity
from surprise import SVD, Dataset, Reader
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.preprocessing import normalize, StandardScaler
from sklearn.feature_selection import SelectKBest, f_regression
import gc
from scipy.sparse import csr_matrix, vstack
import warnings

warnings.filterwarnings('ignore')
import pandas as pd


class ContentBasedRecommender:
    """基于内容的推荐系统"""

    def __init__(self, batch_size=1000, n_features=20):
        self.features = None
        self.batch_size = batch_size
        self.feature_selector = SelectKBest(score_func=f_regression, k=n_features)
        self.scaler = StandardScaler()

    def fit(self, features_df):
        """
        训练模型 - 使用特征选择和标准化
        参数:
            features_df: 景点特征矩阵
        """
        # 标准化特征
        features_scaled = self.scaler.fit_transform(features_df)
        # 特征选择
        self.features = normalize(features_scaled)

    def partial_fit(self, user_ids, item_ids, ratings):
        """支持增量学习"""
        pass  # 内容基础推荐不需要增量学习

    def predict(self, user_ids, item_ids):
        """预测用户对景点的评分"""
        if self.features is None:
            raise ValueError("请先调用fit方法训练模型")

        predictions = []
        for user_id, item_id in zip(user_ids, item_ids):
            # 计算与目标景点的相似度
            item_features = self.features[item_id:item_id + 1]
            similarities = cosine_similarity(item_features, self.features)[0]
            # 使用相似度作为预测分数
            predictions.append(similarities[item_id])

        return np.array(predictions)

    def recommend(self, item_id, n_recommendations=5):
        """为指定景点推荐相似的景点"""
        if self.features is None:
            raise ValueError("请先调用fit方法训练模型")

        n_items = self.features.shape[0]
        item_features = self.features[item_id:item_id + 1]

        # 使用批处理计算相似度
        similarities = []
        for i in range(0, n_items, self.batch_size):
            batch = self.features[i:min(i + self.batch_size, n_items)]
            batch_sim = cosine_similarity(item_features, batch)
            similarities.extend(batch_sim[0])

        # 清理内存
        gc.collect()

        # 获取最相似的景点
        sim_scores = list(enumerate(similarities))
        sim_scores = sorted(sim_scores, key=lambda x: x[1], reverse=True)
        sim_scores = [s for s in sim_scores if s[0] != item_id]  # 排除自身
        sim_scores = sim_scores[:n_recommendations]

        return [i[0] for i in sim_scores]


class CollaborativeFiltering:
    """基于协同过滤的推荐系统"""

    def __init__(self, n_factors=50, n_epochs=10, lr_all=0.005, reg_all=0.02):
        self.n_factors = n_factors
        self.n_epochs = n_epochs
        self.lr_all = lr_all
        self.reg_all = reg_all
        self.model = None
        self.n_items = None
        self.reader = Reader(rating_scale=(0, 5))

    def _create_model(self):
        """创建新的SVD模型"""
        return SVD(
            n_factors=self.n_factors,
            n_epochs=self.n_epochs,
            lr_all=self.lr_all,
            reg_all=self.reg_all,
            random_state=42
        )

    def fit(self, ratings):
        """
        训练模型
        参数:
            ratings: 用户-景点评分矩阵
        """
        data = Dataset.load_from_df(ratings[['user_id', 'item_id', 'rating']], self.reader)
        trainset = data.build_full_trainset()
        self.n_items = len(set(ratings['item_id']))

        # 创建并训练新模型
        self.model = self._create_model()
        self.model.fit(trainset)

    def partial_fit(self, user_ids, item_ids, ratings):
        """支持增量学习"""
        if self.model is None:
            raise ValueError("请先调用fit方法训练模型")

        # 创建新的训练数据
        df = pd.DataFrame({
            'user_id': user_ids,
            'item_id': item_ids,
            'rating': ratings
        })

        # 使用新数据重新训练模型
        self.fit(df)

    def predict(self, user_ids, item_ids):
        """预测用户对景点的评分"""
        if self.model is None:
            raise ValueError("请先调用fit方法训练模型")

        predictions = []
        for user_id, item_id in zip(user_ids, item_ids):
            pred = self.model.predict(user_id, item_id).est
            predictions.append(pred)

        return np.array(predictions)

    def recommend(self, user_id, n_recommendations=5):
        """为指定用户推荐景点"""
        if self.model is None:
            raise ValueError("请先调用fit方法训练模型")

        predictions = []
        for item_id in range(self.n_items):
            pred = self.model.predict(user_id, item_id).est
            predictions.append((item_id, pred))

        predictions.sort(key=lambda x: x[1], reverse=True)
        return [i[0] for i in predictions[:n_recommendations]]


class HybridRecommender:
    """混合推荐系统 - 使用随机森林和稀疏矩阵"""

    def __init__(self, n_estimators=50, max_depth=10, batch_size=1000):
        self.model = RandomForestRegressor(
            n_estimators=n_estimators,
            max_depth=max_depth,
            random_state=42,
            n_jobs=-1,
            max_features='sqrt',  # 使用特征子集
            min_samples_leaf=5,  # 防止过拟合
            bootstrap=True  # 使用bootstrap样本
        )
        self.batch_size = batch_size
        self.scaler = StandardScaler()
        self.item_features = None
        self.feature_dim = None

    def _create_sparse_batch(self, user_indices, item_indices, item_features):
        """创建稀疏特征矩阵"""
        # 用户和物品ID作为特征
        id_features = np.column_stack([user_indices, item_indices])

        # 创建物品特征矩阵
        item_feature_matrix = csr_matrix(item_features[item_indices])

        # 合并所有特征
        return np.hstack([id_features, item_feature_matrix.toarray()])

    def fit(self, interactions, item_features):
        """训练模型 - 使用批处理和稀疏矩阵"""
        print("准备训练数据...")
        n_users, n_items = interactions.shape

        # 标准化物品特征
        self.item_features = self.scaler.fit_transform(item_features)
        self.feature_dim = self.item_features.shape[1]

        # 收集非零交互
        rows, cols = interactions.nonzero()
        values = interactions[rows, cols]

        # 批量处理
        X_batches = []
        y_batches = []

        for start in range(0, len(rows), self.batch_size):
            end = min(start + self.batch_size, len(rows))
            batch_rows = rows[start:end]
            batch_cols = cols[start:end]

            # 创建特征矩阵
            X_batch = self._create_sparse_batch(
                batch_rows,
                batch_cols,
                self.item_features
            )

            X_batches.append(X_batch)
            y_batches.append(values[start:end])

            # 清理内存
            if len(X_batches) % 10 == 0:
                gc.collect()

        # 合并所有批次
        print("合并批次...")
        X = np.vstack(X_batches)
        y = np.concatenate(y_batches)

        # 清理中间数据
        del X_batches, y_batches
        gc.collect()

        # 训练模型
        print(f"开始训练模型，使用 {len(y)} 个样本...")
        self.model.fit(X, y)
        print("模型训练完成！")

    def partial_fit(self, user_ids, item_ids, ratings):
        """支持增量学习"""
        if self.item_features is None:
            raise ValueError("请先调用fit方法训练模型")

        # 创建特征矩阵
        X = self._create_sparse_batch(
            np.array(user_ids),
            np.array(item_ids),
            self.item_features
        )

        # 增量训练
        self.model.fit(X, np.array(ratings))

    def predict(self, user_ids, item_ids):
        """预测用户对景点的评分"""
        if self.item_features is None:
            raise ValueError("请先调用fit方法训练模型")

        # 创建预测批次
        X_pred = self._create_sparse_batch(
            np.array(user_ids),
            np.array(item_ids),
            self.item_features
        )

        # 预测
        return self.model.predict(X_pred)

    def recommend(self, user_id, n_recommendations=5):
        """为指定用户推荐景点"""
        if self.item_features is None:
            raise ValueError("请先调用fit方法训练模型")

        n_items = len(self.item_features)
        predictions = []

        # 批量预测
        for start in range(0, n_items, self.batch_size):
            end = min(start + self.batch_size, n_items)
            item_indices = np.arange(start, end)

            # 创建预测批次
            X_pred = self._create_sparse_batch(
                np.repeat(user_id, end - start),
                item_indices,
                self.item_features
            )

            # 预测
            batch_scores = self.model.predict(X_pred)
            predictions.extend(zip(item_indices, batch_scores))

            # 清理内存
            if len(predictions) % (self.batch_size * 10) == 0:
                gc.collect()

        # 获取top-N推荐
        predictions.sort(key=lambda x: x[1], reverse=True)
        return [i[0] for i in predictions[:n_recommendations]]
