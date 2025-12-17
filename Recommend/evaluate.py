from sklearn.metrics import mean_squared_error, precision_score, recall_score
from sklearn.model_selection import KFold
import numpy as np

def calculate_rmse(y_true, y_pred):
    """计算均方根误差"""
    return np.sqrt(mean_squared_error(y_true, y_pred))

def calculate_precision_recall(y_true, y_pred, threshold=0.5):
    """
    计算精确率和召回率
    参数:
        threshold: 预测分数转换为二元分类的阈值
    """
    # 将连续值转换为二元分类
    y_true_bin = (y_true >= threshold).astype(int)
    y_pred_bin = (y_pred >= threshold).astype(int)
    
    precision = precision_score(y_true_bin, y_pred_bin, average='weighted', zero_division=0)
    recall = recall_score(y_true_bin, y_pred_bin, average='weighted', zero_division=0)
    return precision, recall

def evaluate_model(model, test_data, test_labels, n_splits=5):
    """
    使用交叉验证评估模型性能
    参数:
        model: 推荐模型
        test_data: 测试数据
        test_labels: 真实标签
        n_splits: 交叉验证折数
    返回:
        评估指标字典
    """
    # 获取非零评分的索引
    rows, cols = test_labels.nonzero()
    true_ratings = test_labels[rows, cols]
    
    # 初始化交叉验证
    kf = KFold(n_splits=n_splits, shuffle=True, random_state=42)
    
    # 存储每折的评估结果
    metrics = {
        'RMSE': [],
        'Precision': [],
        'Recall': [],
        'F1': []
    }
    
    # 对每一折进行评估
    for train_idx, val_idx in kf.split(rows):
        # 获取训练集和验证集
        train_rows, val_rows = rows[train_idx], rows[val_idx]
        train_cols, val_cols = cols[train_idx], cols[val_idx]
        train_ratings = true_ratings[train_idx]
        val_ratings = true_ratings[val_idx]
        
        # 在训练集上训练模型
        if hasattr(model, 'partial_fit'):
            model.partial_fit(train_rows, train_cols, train_ratings)
        
        # 在验证集上进行预测
        val_pred = model.predict(val_rows, val_cols)
        
        # 计算评估指标
        rmse = calculate_rmse(val_ratings, val_pred)
        precision, recall = calculate_precision_recall(val_ratings, val_pred)
        f1 = 2 * (precision * recall) / (precision + recall) if (precision + recall) > 0 else 0
        
        # 保存结果
        metrics['RMSE'].append(rmse)
        metrics['Precision'].append(precision)
        metrics['Recall'].append(recall)
        metrics['F1'].append(f1)
    
    # 计算平均指标
    return {
        'RMSE': np.mean(metrics['RMSE']),
        'RMSE_std': np.std(metrics['RMSE']),
        'Precision': np.mean(metrics['Precision']),
        'Precision_std': np.std(metrics['Precision']),
        'Recall': np.mean(metrics['Recall']),
        'Recall_std': np.std(metrics['Recall']),
        'F1': np.mean(metrics['F1']),
        'F1_std': np.std(metrics['F1'])
    }