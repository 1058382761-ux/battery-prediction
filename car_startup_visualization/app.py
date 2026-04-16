import streamlit as st
import numpy as np
import matplotlib.pyplot as plt
import plotly.express as px
import plotly.graph_objects as go
from datetime import datetime

# 页面配置
st.set_page_config(
    page_title="汽车启动过程可视化",
    page_icon="🚗",
    layout="wide"
)

# 标题
st.title("汽车启动过程可视化系统")

# 系统组成与工作逻辑梳理
with st.expander("任务1：系统组成与工作逻辑梳理"):
    st.subheader("汽车供电系统组成")
    st.image("https://trae-api-cn.mchost.guru/api/ide/v1/text_to_image?prompt=汽车供电系统组成框图，包含蓄电池、发电机、电压调节器、各种用电设备，标注每个部件的作用&image_size=landscape_16_9", use_column_width=True)
    
    st.subheader("汽车启动系统组成")
    st.image("https://trae-api-cn.mchost.guru/api/ide/v1/text_to_image?prompt=汽车启动系统组成框图，包含蓄电池、启动开关、起动机、飞轮、曲轴，标注每个部件的作用&image_size=landscape_16_9", use_column_width=True)
    
    st.subheader("汽车点火系统组成")
    st.image("https://trae-api-cn.mchost.guru/api/ide/v1/text_to_image?prompt=汽车点火系统组成框图，包含蓄电池、点火开关、点火线圈、分电器、火花塞，标注每个部件的作用&image_size=landscape_16_9", use_column_width=True)
    
    st.subheader("汽车启动完整工作流程")
    st.write("""
    1. **通电预准备阶段**
       - 插入钥匙并拧到ON位置
       - 蓄电池向各用电设备供电（仪表、燃油泵等）
       - 发动机ECU开始自检
    
    2. **起动机驱动飞轮阶段**
       - 钥匙拧到START位置
       - 启动开关闭合，电流从蓄电池流向起动机
       - 起动机电磁开关吸合，驱动齿轮与飞轮啮合
       - 起动机转动，带动飞轮和曲轴旋转
    
    3. **点火系统工作阶段**
       - 曲轴位置传感器检测到曲轴转动
       - ECU根据传感器信号计算点火提前角
       - 点火线圈产生高压电
       - 高压电通过分电器或直接送到火花塞
       - 火花塞跳火，点燃混合气
    
    4. **发动机启动成功阶段**
       - 混合气燃烧产生动力，发动机转速升高
       - 起动机驱动齿轮与飞轮脱离
       - 发动机进入正常运行状态
    
    5. **发电机接管供电阶段**
       - 发动机转速达到一定值，发电机开始发电
       - 电压调节器调节发电机输出电压
       - 发电机向用电设备供电，并为蓄电池充电
    """)

# 任务2：基于AI的启动过程可视化界面
def simulate_startup(battery_voltage, temperature, fault_condition):
    """模拟汽车启动过程"""
    # 时间序列（0-5秒）
    time = np.linspace(0, 5, 100)
    
    # 初始化参数
    starter_speed = np.zeros_like(time)
    ignition_angle = np.zeros_like(time)
    output_voltage = np.zeros_like(time)
    engine_speed = np.zeros_like(time)
    
    # 模拟不同阶段
    for i, t in enumerate(time):
        if t < 0.5:  # 通电预准备
            output_voltage[i] = battery_voltage
        elif t < 2.0:  # 起动机驱动
            if fault_condition == "蓄电池亏电":
                starter_speed[i] = 500 * (battery_voltage / 12) * (1 - np.exp(-(t-0.5)/0.3)) * 0.5
            else:
                starter_speed[i] = 500 * (battery_voltage / 12) * (1 - np.exp(-(t-0.5)/0.3))
            engine_speed[i] = starter_speed[i] * 0.9
            output_voltage[i] = battery_voltage * (1 - 0.2 * (t-0.5))
        elif t < 3.0:  # 点火系统工作
            if fault_condition == "火花塞不点火":
                ignition_angle[i] = 0
                engine_speed[i] = engine_speed[i-1] * 0.95
            else:
                ignition_angle[i] = 10 * (1 - np.exp(-(t-2.0)/0.2))
                engine_speed[i] = engine_speed[i-1] * 1.2
            output_voltage[i] = battery_voltage * 0.8
        elif t < 4.0:  # 发动机启动成功
            if fault_condition == "火花塞不点火":
                engine_speed[i] = engine_speed[i-1] * 0.9
            else:
                engine_speed[i] = engine_speed[i-1] * 1.1
            output_voltage[i] = battery_voltage * 0.9
        else:  # 发电机接管
            if fault_condition == "火花塞不点火":
                engine_speed[i] = engine_speed[i-1] * 0.8
                output_voltage[i] = battery_voltage * 0.7
            else:
                engine_speed[i] = 1500 + 500 * np.sin(2 * np.pi * 0.5 * (t-4.0))
                output_voltage[i] = 14.5 + 0.5 * np.sin(2 * np.pi * 0.5 * (t-4.0))
    
    return time, starter_speed, ignition_angle, output_voltage, engine_speed

# 输入参数设置
st.subheader("任务2：基于AI的启动过程可视化界面")
col1, col2, col3 = st.columns(3)

with col1:
    battery_voltage = st.slider("蓄电池电压 (V)", min_value=10.0, max_value=13.0, value=12.6, step=0.1)

with col2:
    temperature = st.slider("环境温度 (℃)", min_value=-20, max_value=40, value=25, step=1)

with col3:
    fault_condition = st.selectbox("故障模拟", ["正常", "蓄电池亏电", "火花塞不点火"])

# 模拟启动过程
if st.button("开始模拟启动过程"):
    with st.spinner("模拟启动过程中..."):
        time, starter_speed, ignition_angle, output_voltage, engine_speed = simulate_startup(
            battery_voltage, temperature, fault_condition
        )
    
    # 实时参数变化曲线
    st.subheader("参数变化曲线")
    
    # 起动机转速
    fig1 = go.Figure()
    fig1.add_trace(go.Scatter(x=time, y=starter_speed, mode='lines', name='起动机转速 (rpm)'))
    fig1.update_layout(title="起动机转速变化", xaxis_title="时间 (s)", yaxis_title="转速 (rpm)")
    st.plotly_chart(fig1, use_container_width=True)
    
    # 点火提前角
    fig2 = go.Figure()
    fig2.add_trace(go.Scatter(x=time, y=ignition_angle, mode='lines', name='点火提前角 (°)'))
    fig2.update_layout(title="点火提前角变化", xaxis_title="时间 (s)", yaxis_title="角度 (°)")
    st.plotly_chart(fig2, use_container_width=True)
    
    # 输出电压
    fig3 = go.Figure()
    fig3.add_trace(go.Scatter(x=time, y=output_voltage, mode='lines', name='输出电压 (V)'))
    fig3.update_layout(title="输出电压变化", xaxis_title="时间 (s)", yaxis_title="电压 (V)")
    st.plotly_chart(fig3, use_container_width=True)
    
    # 发动机转速
    fig4 = go.Figure()
    fig4.add_trace(go.Scatter(x=time, y=engine_speed, mode='lines', name='发动机转速 (rpm)'))
    fig4.update_layout(title="发动机转速变化", xaxis_title="时间 (s)", yaxis_title="转速 (rpm)")
    st.plotly_chart(fig4, use_container_width=True)
    
    # 启动过程可视化
    st.subheader("启动过程动态可视化")
    
    # 阶段说明
    phases = [
        {"name": "通电预准备", "time": "0-0.5s", "description": "蓄电池向各用电设备供电，ECU开始自检"},
        {"name": "起动机驱动飞轮", "time": "0.5-2.0s", "description": "起动机转动，带动飞轮和曲轴旋转"},
        {"name": "点火系统工作", "time": "2.0-3.0s", "description": "火花塞跳火，点燃混合气"},
        {"name": "发动机启动成功", "time": "3.0-4.0s", "description": "发动机转速升高，起动机脱离"},
        {"name": "发电机接管供电", "time": "4.0s以后", "description": "发电机开始发电，为蓄电池充电"}
    ]
    
    for i, phase in enumerate(phases):
        with st.expander(f"{i+1}. {phase['name']} ({phase['time']})"):
            st.write(phase['description'])
            if fault_condition != "正常":
                if fault_condition == "蓄电池亏电" and phase['name'] == "起动机驱动飞轮":
                    st.warning("故障：蓄电池亏电，起动机转速明显降低，可能无法启动发动机")
                elif fault_condition == "火花塞不点火" and phase['name'] == "点火系统工作":
                    st.warning("故障：火花塞不点火，发动机无法正常启动，转速逐渐下降")
    
    # 能量流动可视化
    st.subheader("能量流动可视化")
    st.image("https://trae-api-cn.mchost.guru/api/ide/v1/text_to_image?prompt=汽车启动过程能量流动图，展示从蓄电池到起动机、点火系统的电流路径，以及起动机到飞轮的动力传递路径，用动画效果标出能量流动方向&image_size=landscape_16_9", use_column_width=True)

# 项目信息
st.sidebar.title("项目信息")
st.sidebar.write("基于AI的汽车启动过程可视化系统")
st.sidebar.write("使用Streamlit框架开发")
st.sidebar.write(f"最后更新：{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")