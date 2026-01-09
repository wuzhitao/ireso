#!/bin/bash
# Git Bash专用部署检查脚本

echo "🚀 部署检查脚本 (Git Bash)"
echo "========================"

# 颜色定义
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
RED='\033[0;31m'
CYAN='\033[0;36m'
NC='\033[0m'

# 检查工具
check_tool() {
    local tool=$1
    local name=$2
    
    if command -v $tool &> /dev/null; then
        echo -e "${GREEN}✅ $name: 已安装${NC}"
        return 0
    else
        echo -e "${RED}❌ $name: 未安装${NC}"
        return 1
    fi
}

# 检查Python环境
check_python() {
    echo -e "${CYAN}🐍 检查Python环境...${NC}"
    
    if ! command -v python &> /dev/null; then
        if command -v python3 &> /dev/null; then
            PYTHON_CMD="python3"
            echo -e "${YELLOW}⚠️  使用python3作为python${NC}"
        else
            echo -e "${RED}❌ Python未安装${NC}"
            echo "请安装Python 3.10+ 并确保在PATH中"
            return 1
        fi
    else
        PYTHON_CMD="python"
    fi
    
    local version=$($PYTHON_CMD --version 2>&1)
    echo -e "${GREEN}✅ $version${NC}"
    return 0
}

# 安装依赖
install_deps() {
    echo -e "${CYAN}📦 安装Python依赖...${NC}"
    
    if [ ! -f "requirements.txt" ]; then
        echo -e "${YELLOW}⚠️  未找到requirements.txt${NC}"
        return 0
    fi
    
    $PYTHON_CMD -m pip install --upgrade pip
    $PYTHON_CMD -m pip install -r requirements.txt
    
    if [ $? -eq 0 ]; then
        echo -e "${GREEN}✅ 依赖安装完成${NC}"
    else
        echo -e "${RED}❌ 依赖安装失败${NC}"
        return 1
    fi
}

# 运行基本测试
run_basic_tests() {
    echo -e "${CYAN}🧪 运行基本测试...${NC}"
    
    # 安装pytest如果不存在
    $PYTHON_CMD -m pip install pytest -q
    
    # 检查测试目录
    if [ -d "tests/core" ]; then
        echo "运行核心模块测试..."
        $PYTHON_CMD -m pytest tests/core/ -v --tb=short
    fi
    
    if [ -d "tests/data_processing" ]; then
        echo "运行数据处理测试..."
        $PYTHON_CMD -m pytest tests/data_processing/ -v --tb=short
    fi
}

# 检查Docker
check_docker() {
    echo -e "${CYAN}🐳 检查Docker环境...${NC}"
    
    if ! command -v docker &> /dev/null; then
        echo -e "${YELLOW}⚠️  Docker未安装，跳过容器化检查${NC}"
        echo "如需Docker支持，请安装Docker Desktop for Windows"
        return 0
    fi
    
    echo -e "${GREEN}✅ Docker已安装: $(docker --version)${NC}"
    
    # 如果存在Dockerfile，显示构建命令
    if [ -f "Dockerfile" ]; then
        echo ""
        echo -e "${CYAN}🐳 Docker构建命令:${NC}"
        echo "  docker build -t ireso-mvp:latest ."
        echo "  docker-compose up -d"
        echo ""
    fi
}

# 主函数
main() {
    echo -e "${CYAN}开始部署检查...${NC}"
    echo ""
    
    # 1. 检查基础工具
    check_tool git "Git"
    check_tool python "Python"
    
    # 2. 检查Python环境
    if ! check_python; then
        exit 1
    fi
    
    # 3. 安装依赖
    install_deps
    
    echo ""
    echo -e "${CYAN}🧪 测试阶段${NC}"
    echo "========================"
    
    # 4. 运行测试
    run_basic_tests
    
    echo ""
    echo -e "${CYAN}🔧 环境检查${NC}"
    echo "========================"
    
    # 5. 检查Docker
    check_docker
    
    # 6. 检查API服务
    if [ -f "src/interfaces/api_server.py" ]; then
        echo -e "${CYAN}🌐 API服务检查${NC}"
        echo -e "${GREEN}✅ API服务模块存在${NC}"
        echo "启动命令: $PYTHON_CMD src/interfaces/api_server.py"
    fi
    
    echo ""
    echo -e "${CYAN}🚀 部署总结${NC}"
    echo "========================"
    
    echo -e "${GREEN}✅ 部署检查完成！${NC}"
    echo ""
    echo -e "${YELLOW}💡 下一步建议:${NC}"
    echo "1. 验证环境: $PYTHON_CMD -c \"import sys; print('Python:', sys.version[:5])\""
    echo "2. 开发测试: $PYTHON_CMD main.py --help"
    echo "3. 完整测试: $PYTHON_CMD -m pytest tests/ -v"
    echo "4. 启动服务: $PYTHON_CMD src/interfaces/api_server.py"
    echo ""
    echo -e "${CYAN}📝 Git Bash提示:${NC}"
    echo "- 使用 ireso-start <任务名> 开始新功能"
    echo "- 使用 ireso-finish 完成任务"
    echo "- 使用 ireso-update 更新代码"
    echo "- 使用 ireso-status 查看状态"
    
    echo ""
    read -p "是否要启动API服务测试？(y/n): " -n 1 -r
    echo
    if [[ $REPLY =~ ^[Yy]$ ]] && [ -f "src/interfaces/api_server.py" ]; then
        echo -e "${CYAN}🚀 启动API服务测试...${NC}"
        echo "按 Ctrl+C 停止服务"
        $PYTHON_CMD src/interfaces/api_server.py
    fi
}

# 运行主函数
main "$@"
