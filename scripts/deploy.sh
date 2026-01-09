#!/bin/bash
# 极简部署脚本

set -e

echo "🚀 开始部署检查..."
echo "========================"

# 1. 检查Python环境
echo "🔍 检查Python环境..."
python --version || { echo "❌ Python未安装"; exit 1; }

# 2. 安装依赖
echo "📦 安装依赖..."
pip install -r requirements.txt

# 3. 运行核心测试
echo "🧪 运行核心测试..."
python -m pytest tests/core/ -v

# 4. 检查Docker（可选）
if [ -f "Dockerfile" ]; then
    echo "🐳 检查Docker..."
    docker --version || echo "⚠️  Docker未安装，跳过容器化检查"
fi

# 5. 检查API服务
if [ -f "src/interfaces/api_server.py" ]; then
    echo "🌐 API服务可用"
    echo "   启动命令: python src/interfaces/api_server.py"
fi

echo ""
echo "========================"
echo "✅ 部署检查完成！"
echo ""
echo "💡 下一步:"
echo "  开发: python main.py --help"
echo "  测试: python -m pytest tests/ -v"
echo "  部署: docker-compose up -d (如果配置了Docker)"