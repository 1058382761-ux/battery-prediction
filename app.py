from flask import Flask, render_template, request, jsonify
import numpy as np
import pandas as pd
import joblib
import base64
from io import BytesIO
import matplotlib.pyplot as plt

app = Flask(__name__)

# 加载模型和scaler
model = joblib.load('battery_soh_model.joblib')
scaler = joblib.load('scaler.joblib')

# 首页
@app.route('/')
def index():
    return render_template('index.html')

# 预测SOH
@app.route('/predict', methods=['POST'])
def predict():
    try:
        # 获取表单数据
        cycle = float(request.form['cycle'])
        voltage = float(request.form['voltage'])
        current = float(request.form['current'])
        temperature = float(request.form['temperature'])
        capacity = float(request.form['capacity'])
        capacity_decay_rate = float(request.form['capacity_decay_rate'])
        voltage_trend = float(request.form['voltage_trend'])
        
        # 构建特征向量
        features = np.array([[cycle, voltage, current, temperature, capacity, capacity_decay_rate, voltage_trend]])
        
        # 数据标准化
        features_scaled = scaler.transform(features)
        
        # 预测SOH
        soh_pred = model.predict(features_scaled)[0]
        
        # 生成预测结果图
        plt.figure(figsize=(8, 6))
        plt.bar(['预测SOH'], [soh_pred])
        plt.ylim(0, 100)
        plt.ylabel('SOH (%)')
        plt.title('电池健康状态预测结果')
        plt.grid(True)
        
        # 将图转换为base64编码
        buffer = BytesIO()
        plt.savefig(buffer, format='png')
        buffer.seek(0)
        image_base64 = base64.b64encode(buffer.getvalue()).decode('utf-8')
        plt.close()
        
        return render_template('result.html', soh_pred=soh_pred, image_base64=image_base64)
    except Exception as e:
        return jsonify({'error': str(e)})

# 批量预测
@app.route('/batch_predict', methods=['POST'])
def batch_predict():
    try:
        # 检查是否有文件上传
        if 'file' not in request.files:
            return jsonify({'error': '请上传CSV文件'})
        
        file = request.files['file']
        if file.filename == '':
            return jsonify({'error': '请选择文件'})
        
        # 读取CSV文件
        df = pd.read_csv(file)
        
        # 检查必要的列
        required_columns = ['Cycle', 'Voltage', 'Current', 'Temperature', 'Capacity', 'Capacity_Decay_Rate', 'Voltage_Trend']
        if not all(col in df.columns for col in required_columns):
            return jsonify({'error': 'CSV文件缺少必要的列'})
        
        # 提取特征
        X = df[required_columns]
        
        # 数据标准化
        X_scaled = scaler.transform(X)
        
        # 预测SOH
        df['Predicted_SOH'] = model.predict(X_scaled)
        
        # 生成预测结果图
        plt.figure(figsize=(10, 6))
        if 'SOH' in df.columns:
            plt.scatter(df['SOH'], df['Predicted_SOH'], alpha=0.7)
            plt.plot([min(df['SOH']), max(df['SOH'])], [min(df['SOH']), max(df['SOH'])], 'r--', lw=2)
            plt.xlabel('真实SOH值')
            plt.ylabel('预测SOH值')
            plt.title('预测值与真实值对比')
        else:
            plt.plot(df['Cycle'], df['Predicted_SOH'], 'b-', alpha=0.7)
            plt.xlabel('循环次数')
            plt.ylabel('预测SOH值')
            plt.title('SOH预测趋势')
        plt.grid(True)
        
        # 将图转换为base64编码
        buffer = BytesIO()
        plt.savefig(buffer, format='png')
        buffer.seek(0)
        image_base64 = base64.b64encode(buffer.getvalue()).decode('utf-8')
        plt.close()
        
        # 将结果转换为HTML表格
        table_html = df.to_html(classes='table table-striped', index=False)
        
        return render_template('batch_result.html', table_html=table_html, image_base64=image_base64)
    except Exception as e:
        return jsonify({'error': str(e)})

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)