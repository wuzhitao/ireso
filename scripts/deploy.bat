@echo off
chcp 65001 >nul
echo 🚀 极简部署脚本
echo ========================

python --version
if %ERRORLEVEL% NEQ 0 (
    echo ❌ Python未安装
    pause
    exit /b 1
)

echo 📦 安装依赖...
pip install -r requirements.txt

echo 🧪 运行测试...
python -m pytest tests/core/ -v

if exist Dockerfile (
    echo 🐳 发现Docker配置
    echo   构建: docker build -t ireso-mvp:latest .
)

if exist "src\interfaces\api_server.py" (
    echo 🌐 API服务可用
    echo   启动: python src\interfaces\api_server.py
)

echo.
echo ========================
echo ✅ 部署检查完成！
pause