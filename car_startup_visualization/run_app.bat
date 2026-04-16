@echo off

REM 检查Python是否安装
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo 错误：未安装Python。请先安装Python 3.8或更高版本。
    pause
    exit /b 1
)

REM 检查是否安装了必要的依赖
python -c "import streamlit, numpy, matplotlib, plotly" >nul 2>&1
if %errorlevel% neq 0 (
    echo 正在安装必要的依赖...
    pip install --user streamlit numpy matplotlib plotly
    if %errorlevel% neq 0 (
        echo 安装依赖失败，请手动安装：pip install streamlit numpy matplotlib plotly
        pause
        exit /b 1
    )
)

REM 运行应用
echo 正在启动汽车启动过程可视化系统...
streamlit run app.py

pause