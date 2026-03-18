import numpy as np
import pandas as pd
import random

# 设置随机种子
np.random.seed(42)

# 生成数据
n_samples = 1000

# 循环次数
cycles = np.arange(1, n_samples + 1)

# 初始容量
initial_capacity = 5.0  # Ah

# 容量衰减模型（指数衰减）
capacity = initial_capacity * np.exp(-0.001 * cycles)

# 添加一些噪声
capacity += np.random.normal(0, 0.05, n_samples)

# 计算SOH (State of Health)
soh = (capacity / initial_capacity) * 100

# 电压（与容量和电流相关）
voltage = 3.2 + 0.5 * (capacity / initial_capacity) + np.random.normal(0, 0.1, n_samples)

# 电流（随机值，范围在-2A到2A之间）
current = np.random.uniform(-2, 2, n_samples)

# 温度（随机值，范围在20℃到45℃之间）
temperature = np.random.uniform(20, 45, n_samples)

# 创建DataFrame
data = pd.DataFrame({
    'Cycle': cycles,
    'Voltage': voltage,
    'Current': current,
    'Temperature': temperature,
    'Capacity': capacity,
    'SOH': soh
})

# 保存数据
data.to_csv('battery_data.csv', index=False)
print("数据生成完成，已保存到 battery_data.csv")
print("数据预览:")
print(data.head())