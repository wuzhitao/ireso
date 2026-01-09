#!/bin/bash

# 源网荷储组合优化系统 - 依赖安装脚本 (Linux/Mac)
# 使用方法: chmod +x install_deps.sh && ./install_deps.sh

set -e

echo "========================================="
echo "源网荷储组合优化系统 - 依赖安装脚本"
echo "========================================="

# 检查Python版本
echo "检查Python版本..."
python_version=$(python3 -c 'import sys; print(f"{sys.version_info.major}.{sys.version_info.minor}")')
required_version="3.8"

if [[ $(echo "$python_version >= $required_version" | bc) -eq 1 ]]; then
    echo "✓ Python版本满足要求: $python_version"
else
    echo "✗ Python版本过低，要求 >= $required_version，当前: $python_version"
    exit 1
fi

# 检查pip
echo "检查pip..."
if command -v pip3 &> /dev/null; then
    echo "✓ pip已安装"
    PIP_CMD="pip3"
elif command -v pip &> /dev/null; then
    echo "✓ pip已安装"
    PIP_CMD="pip"
else
    echo "✗ pip未安装，正在安装pip..."
    curl https://bootstrap.pypa.io/get-pip.py -o get-pip.py
    python3 get-pip.py
    rm get-pip.py
    PIP_CMD="pip3"
fi

# 创建虚拟环境
echo "创建虚拟环境..."
if [ ! -d "venv" ]; then
    python3 -m venv venv
    echo "✓ 虚拟环境创建成功"
else
    echo "✓ 虚拟环境已存在"
fi

# 激活虚拟环境
echo "激活虚拟环境..."
source venv/bin/activate

# 升级pip
echo "升级pip..."
$PIP_CMD install --upgrade pip

# 安装依赖
echo "安装项目依赖..."
$PIP_CMD install -r requirements.txt

# 检查关键依赖
echo "检查关键依赖..."

check_dependency() {
    python3 -c "import $1" 2>/dev/null
    if [ $? -eq 0 ]; then
        echo "✓ $1 安装成功"
    else
        echo "✗ $1 安装失败"
    fi
}

echo "检查核心依赖..."
check_dependency numpy
check_dependency pandas
check_dependency scipy

echo "检查机器学习依赖..."
check_dependency sklearn
check_dependency xgboost

echo "检查优化求解依赖..."
check_dependency pulp

echo "检查API依赖..."
check_dependency fastapi
check_dependency uvicorn

# 创建必要目录
echo "创建项目目录..."
mkdir -p data/sample
mkdir -p models/forecasting
mkdir -p models/clustering
mkdir -p logs
mkdir -p results

# 复制配置文件（如果不存在）
echo "检查配置文件..."
if [ ! -f "config/base.yaml" ]; then
    echo "警告: config/base.yaml 不存在，请手动创建"
fi

if [ ! -f "config/forecasting.yaml" ]; then
    echo "警告: config/forecasting.yaml 不存在，请手动创建"
fi

if [ ! -f "config/optimization.yaml" ]; then
    echo "警告: config/optimization.yaml 不存在，请手动创建"
fi

echo ""
echo "========================================="
echo "安装完成！"
echo "========================================="
echo ""
echo "使用以下命令激活虚拟环境:"
echo "  source venv/bin/activate"
echo ""
echo "运行测试:"
echo "  python main.py test --unit"
echo ""
echo "启动API服务器:"
echo "  python main.py server"
echo ""
echo "执行预测示例:"
echo "  python main.py forecast --data-type load --hours 24"
echo ""
echo "执行优化示例:"
echo "  python main.py optimize --sample --visualize"