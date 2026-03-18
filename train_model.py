import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_squared_error, mean_absolute_error, r2_score
import joblib
import matplotlib.pyplot as plt
import os

# 加载数据
data = pd.read_csv('battery_data.csv')

# 数据预处理
# 检查缺失值
print("缺失值检查:")
print(data.isnull().sum())

# 处理异常值（这里使用简单的上下限方法）
for col in ['Voltage', 'Current', 'Temperature', 'Capacity', 'SOH']:
    Q1 = data[col].quantile(0.25)
    Q3 = data[col].quantile(0.75)
    IQR = Q3 - Q1
    lower_bound = Q1 - 1.5 * IQR
    upper_bound = Q3 + 1.5 * IQR
    data = data[(data[col] >= lower_bound) & (data[col] <= upper_bound)]

# 特征工程
# 添加容量衰减率
capacity_diff = data['Capacity'].diff().fillna(0)
data['Capacity_Decay_Rate'] = capacity_diff

# 添加电压变化趋势
voltage_diff = data['Voltage'].diff().fillna(0)
data['Voltage_Trend'] = voltage_diff

# 选择特征和目标变量
features = ['Cycle', 'Voltage', 'Current', 'Temperature', 'Capacity', 'Capacity_Decay_Rate', 'Voltage_Trend']
target = 'SOH'

X = data[features]
y = data[target]

# 数据划分
train_ratio = 0.7
val_ratio = 0.15
test_ratio = 0.15

X_train, X_temp, y_train, y_temp = train_test_split(X, y, test_size=1 - train_ratio, random_state=42)
X_val, X_test, y_val, y_test = train_test_split(X_temp, y_temp, test_size=test_ratio/(test_ratio + val_ratio), random_state=42)

# 数据标准化
scaler = StandardScaler()
X_train_scaled = scaler.fit_transform(X_train)
X_val_scaled = scaler.transform(X_val)
X_test_scaled = scaler.transform(X_test)

# 模型训练
model = RandomForestRegressor(n_estimators=100, random_state=42)
model.fit(X_train_scaled, y_train)

# 模型评估
# 在验证集上评估
y_val_pred = model.predict(X_val_scaled)
val_mse = mean_squared_error(y_val, y_val_pred)
val_mae = mean_absolute_error(y_val, y_val_pred)
val_r2 = r2_score(y_val, y_val_pred)

print("\n验证集评估结果:")
print(f"MSE: {val_mse:.4f}")
print(f"MAE: {val_mae:.4f}")
print(f"R²: {val_r2:.4f}")

# 在测试集上评估
y_test_pred = model.predict(X_test_scaled)
test_mse = mean_squared_error(y_test, y_test_pred)
test_mae = mean_absolute_error(y_test, y_test_pred)
test_r2 = r2_score(y_test, y_test_pred)

print("\n测试集评估结果:")
print(f"MSE: {test_mse:.4f}")
print(f"MAE: {test_mae:.4f}")
print(f"R²: {test_r2:.4f}")

# 可视化预测结果
plt.figure(figsize=(10, 6))
plt.scatter(y_test, y_test_pred, alpha=0.7)
plt.plot([min(y_test), max(y_test)], [min(y_test), max(y_test)], 'r--', lw=2)
plt.xlabel('真实SOH值')
plt.ylabel('预测SOH值')
plt.title('预测值与真实值对比')
plt.grid(True)
plt.savefig('prediction_plot.png')
print("\n预测结果对比图已保存到 prediction_plot.png")

# 保存模型和 scaler
joblib.dump(model, 'battery_soh_model.joblib')
joblib.dump(scaler, 'scaler.joblib')
print("\n模型和 scaler 已保存")

# 特征重要性分析
feature_importances = model.feature_importances_
feature_names = features

print("\n特征重要性:")
for name, importance in zip(feature_names, feature_importances):
    print(f"{name}: {importance:.4f}")

# 可视化特征重要性
plt.figure(figsize=(10, 6))
plt.barh(feature_names, feature_importances)
plt.xlabel('重要性')
plt.ylabel('特征')
plt.title('特征重要性分析')
plt.savefig('feature_importance.png')
print("\n特征重要性图已保存到 feature_importance.png")