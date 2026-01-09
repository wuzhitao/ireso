# 🐚 **Git Bash专用方案（Windows最佳实践）**

## 📋 **核心思路**

- **统一使用Git Bash**：所有成员都使用Git Bash（安装Git for Windows时自带）
- **纯shell脚本**：只需一套.sh脚本，兼容性最好
- **简化配置**：针对Git Bash环境优化

---

## 🗂️ **Git Bash专用目录结构**

```bash
lreso/
├── .git/                      # Git仓库
├── scripts/                   # 纯shell脚本
│   ├── git-setup.sh          # Git Bash专用初始化
│   ├── git-workflow.sh       # Git Bash工作流
│   ├── deploy.sh             # 部署脚本
│   └── check-env.sh          # 环境检查
├── docs/
│   ├── git-guide.md          # 通用指南
│   └── gitbash-guide.md      # Git Bash专用指南
└── 项目文件...
```

---

## 🔧 **Git Bash专用脚本**

### **1. Git Bash初始化脚本** (`scripts/git-setup.sh`)

```bash
#!/bin/bash
# Git Bash专用初始化脚本

echo "🚀 Git Bash环境设置"
echo "========================"

# 检查是否在Git Bash中运行
if [ -z "$MSYSTEM" ]; then
    echo "⚠️  提示：建议在Git Bash中运行此脚本"
    echo "   如果你在使用其他终端，可能遇到路径问题"
    read -p "继续？(y/n): " -n 1 -r
    echo
    if [[ ! $REPLY =~ ^[Yy]$ ]]; then
        exit 1
    fi
fi

# 检查Git是否安装
if ! command -v git &> /dev/null; then
    echo "❌ Git未安装，请先安装Git for Windows"
    echo "📥 下载: https://git-scm.com/download/win"
    echo "💡 安装时记得勾选'Git Bash'"
    exit 1
fi

# 显示Git版本
git_version=$(git --version)
echo "✅ $git_version"

# 检查Python
if ! command -v python &> /dev/null; then
    if command -v python3 &> /dev/null; then
        alias python=python3
        echo "⚠️  使用python3作为python"
    else
        echo "❌ Python未安装，请先安装Python 3.10+"
        echo "📥 下载: https://www.python.org/downloads/"
        echo "💡 安装时记得勾选'Add Python to PATH'"
        exit 1
    fi
fi

python_version=$(python --version 2>&1)
echo "✅ $python_version"

# 1. 初始化Git仓库（如果未初始化）
if [ ! -d ".git" ]; then
    echo "📁 初始化Git仓库..."
    git init
fi

# 2. 配置用户信息（如果未配置）
if [ -z "$(git config user.name)" ]; then
    echo "👤 配置Git用户信息..."
    read -p "你的名字: " git_name
    read -p "你的邮箱: " git_email
    git config user.name "$git_name"
    git config user.email "$git_email"
fi

# 3. 配置Git Bash优化设置
echo "⚙️  配置Git Bash优化..."

# 设置换行符自动转换（Windows友好）
git config core.autocrlf true

# 禁用引号路径转换（防止中文乱码）
git config core.quotepath false

# 设置默认编辑器（可选）
if command -v code &> /dev/null; then
    git config core.editor "code --wait"
    echo "✅ 设置VSCode为默认编辑器"
fi

# 4. 设置默认分支
echo "🌿 设置默认分支..."
current_branch=$(git branch --show-current 2>/dev/null || echo "")
if [ -z "$current_branch" ]; then
    git checkout -b main
else
    if [ "$current_branch" != "main" ]; then
        git branch -M main
    fi
fi

# 5. 创建.gitignore（Git Bash优化版）
echo "📄 创建.gitignore..."
cat > .gitignore << 'EOF'
# Python
__pycache__/
*.py[cod]
*$py.class
*.so
.Python
build/
dist/
*.egg-info/

# Virtual Environment
venv/
.env
.env.local
.env*.local

# IDE
.vscode/
.idea/
*.swp
*.swo
*~

# OS - Git Bash特定
Thumbs.db
Desktop.ini
*.lnk

# 项目文件
data/processed/
data/cache/
logs/
models/
*.zip
temp/

# 测试覆盖
.coverage
htmlcov/
.pytest_cache/
EOF

# 6. 创建简化的Git钩子
echo "🎣 创建Git钩子..."
mkdir -p .githooks

cat > .githooks/pre-commit << 'EOF'
#!/bin/bash
echo "🔍 Git Bash预提交检查..."

# 1. 检查是否有.py文件
if git diff --cached --name-only | grep -q '\.py$'; then
    echo "🐍 检查Python文件..."
  
    # 检查Python语法
    for file in $(git diff --cached --name-only --diff-filter=ACM | grep '\.py$'); do
        if ! python -m py_compile "$file" 2>/dev/null; then
            echo "❌ 语法错误在: $file"
            exit 1
        fi
    done
    echo "✅ Python语法检查通过"
fi

# 2. 检查文件大小（防止提交大文件）
MAX_SIZE=5242880  # 5MB
for file in $(git diff --cached --name-only --diff-filter=ACM); do
    size=$(wc -c < "$file" 2>/dev/null || echo 0)
    if [ "$size" -gt "$MAX_SIZE" ]; then
        echo "⚠️  文件过大: $file ($((size/1024/1024))MB)"
        echo "   考虑使用git-lfs或忽略此文件"
    fi
done

# 3. 检查提交消息格式（建议性）
COMMIT_MSG_FILE=$1
if [ -f "$COMMIT_MSG_FILE" ]; then
    msg=$(cat "$COMMIT_MSG_FILE")
    if ! echo "$msg" | grep -q "\[phase:[0-9]+\]"; then
        echo "💡 建议：提交消息包含阶段标记，如 [phase:1]"
    fi
fi

echo "✅ 预提交检查完成"
exit 0
EOF

chmod +x .githooks/pre-commit
git config core.hooksPath .githooks

# 7. 创建快捷命令别名（可选）
echo "🚀 创建快捷别名..."
cat >> ~/.bashrc << 'EOF'

# LRESO项目快捷命令
alias lreso-start='./scripts/git-workflow.sh start'
alias lreso-finish='./scripts/git-workflow.sh finish'
alias lreso-update='./scripts/git-workflow.sh update'
alias lreso-status='./scripts/git-workflow.sh status'
alias lreso-deploy='./scripts/deploy.sh'

echo "✅ LRESO快捷命令已添加"
echo "  使用: lreso-start <任务名>"
echo "  使用: lreso-finish"
EOF

# 8. 设置工作流脚本权限
chmod +x scripts/*.sh 2>/dev/null || true

echo ""
echo "========================"
echo "🎉 Git Bash环境设置完成！"
echo ""
echo "📋 下一步操作："
echo "1. 重启Git Bash使别名生效"
echo "2. 添加远程仓库: git remote add origin <仓库地址>"
echo "3. 首次推送: git push -u origin main"
echo "4. 创建开发分支: git checkout -b develop && git push -u origin develop"
echo ""
echo "🛠️  可用命令："
echo "  ./scripts/git-workflow.sh start <任务名>"
echo "  ./scripts/git-workflow.sh finish"
echo "  ./scripts/git-workflow.sh update"
echo ""
echo "💡 提示：Git Bash中可以使用大部分Linux命令"
```

### **2. Git Bash工作流脚本** (`scripts/git-workflow.sh`)

```bash
#!/bin/bash
# Git Bash工作流助手（简化版）

# 颜色定义
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
CYAN='\033[0;36m'
NC='\033[0m' # No Color

# 打印函数
print_info() { echo -e "${CYAN}ℹ️  $1${NC}"; }
print_success() { echo -e "${GREEN}✅ $1${NC}"; }
print_warning() { echo -e "${YELLOW}⚠️  $1${NC}"; }
print_error() { echo -e "${RED}❌ $1${NC}"; }
print_step() { echo -e "${BLUE}🔸 $1${NC}"; }

# 帮助信息
show_help() {
    echo -e "${CYAN}Git Bash工作流助手${NC}"
    echo "专门为Git Bash优化的开发工具"
    echo ""
    echo "使用方法: ./git-workflow.sh <命令> [参数]"
    echo ""
    echo -e "${YELLOW}命令:${NC}"
    echo -e "  ${GREEN}start <任务名>${NC}    - 开始新功能开发"
    echo -e "  ${GREEN}finish${NC}           - 完成当前功能"
    echo -e "  ${GREEN}update${NC}           - 更新本地代码"
    echo -e "  ${GREEN}status${NC}           - 查看当前状态"
    echo -e "  ${GREEN}cleanup${NC}          - 清理已合并分支"
    echo -e "  ${GREEN}switch <分支名>${NC}   - 快速切换分支"
    echo -e "  ${GREEN}log${NC}              - 查看美化日志"
    echo -e "  ${GREEN}help${NC}             - 显示帮助"
    echo ""
    echo -e "${YELLOW}示例:${NC}"
    echo "  ./git-workflow.sh start fix-forecast-bug"
    echo "  ./git-workflow.sh finish"
    echo ""
    echo -e "${CYAN}快捷命令（设置后可用）:${NC}"
    echo "  lreso-start <任务名>    # 同 ./git-workflow.sh start"
    echo "  lreso-finish           # 同 ./git-workflow.sh finish"
    echo "  lreso-update           # 同 ./git-workflow.sh update"
}

# 检查Git仓库
check_git_repo() {
    if [ ! -d ".git" ]; then
        print_error "当前目录不是Git仓库"
        exit 1
    fi
}

# 检查当前分支
get_current_branch() {
    git branch --show-current
}

# 开始新功能
start_feature() {
    check_git_repo
  
    if [ -z "$1" ]; then
        print_error "请提供任务名称"
        echo "示例: ./git-workflow.sh start fix-bug"
        exit 1
    fi
  
    local task_name="$1"
  
    print_step "开始新任务: $task_name"
  
    # 切换到develop分支
    print_info "切换到develop分支..."
    git checkout develop 2>/dev/null || {
        print_warning "develop分支不存在，从main创建..."
        git checkout main
        git checkout -b develop
    }
  
    # 拉取最新代码
    print_info "拉取最新代码..."
    git pull origin develop
  
    # 创建功能分支
    local branch_name="feature/$task_name"
    print_info "创建分支: $branch_name"
    git checkout -b "$branch_name"
  
    print_success "✅ 新分支创建完成: $branch_name"
    print_info "💡 开始开发吧！完成后运行: ./git-workflow.sh finish"
}

# 完成当前功能
finish_feature() {
    check_git_repo
  
    local current_branch=$(get_current_branch)
  
    # 检查是否在功能分支
    if [[ "$current_branch" == "main" || "$current_branch" == "develop" ]]; then
        print_error "当前在 $current_branch 分支"
        print_info "请在功能分支上运行此命令"
        exit 1
    fi
  
    print_step "完成任务: $current_branch"
  
    # 检查是否有未提交的更改
    if ! git diff --quiet || ! git diff --cached --quiet; then
        print_info "发现未提交的更改"
        git status --short
      
        read -p "是否提交更改？(y/n): " -n 1 -r
        echo
        if [[ $REPLY =~ ^[Yy]$ ]]; then
            read -p "提交消息: " commit_msg
            git add .
            git commit -m "$commit_msg [phase:1]"
            print_success "更改已提交"
        else
            print_warning "未提交更改，继续合并..."
        fi
    fi
  
    # 切换到develop分支
    print_info "切换到develop分支..."
    git checkout develop
    git pull origin develop
  
    # 合并功能分支
    print_info "合并分支 $current_branch..."
    git merge --no-ff "$current_branch" -m "Merge $current_branch [phase:1]"
  
    # 推送到远程
    print_info "推送到远程仓库..."
    git push origin develop
  
    # 删除本地分支
    print_info "删除本地分支..."
    git branch -d "$current_branch"
  
    print_success "✅ 任务完成！分支 $current_branch 已合并到develop"
}

# 更新本地代码
update_local() {
    check_git_repo
  
    print_step "更新本地代码库..."
  
    # 获取远程更新
    print_info "获取远程更新..."
    git fetch origin
  
    # 更新develop分支
    print_info "更新develop分支..."
    git checkout develop
    git pull origin develop
  
    # 如果当前在其他分支，尝试rebase
    local current_branch=$(get_current_branch)
    if [[ "$current_branch" != "develop" && "$current_branch" != "main" ]]; then
        print_info "更新功能分支: $current_branch"
        git checkout "$current_branch"
      
        # 尝试rebase，如果冲突则提示
        if git rebase develop; then
            print_success "✅ 分支 $current_branch 更新完成"
        else
            print_error "❌ 更新冲突，请手动解决"
            print_info "解决冲突后运行: git rebase --continue"
            print_info "或取消: git rebase --abort"
            return 1
        fi
    else
        print_success "✅ 代码库更新完成"
    fi
}

# 查看状态
show_status() {
    check_git_repo
  
    echo -e "${CYAN}📊 Git状态报告${NC}"
    echo "========================"
  
    # 当前分支
    local current_branch=$(get_current_branch)
    echo -e "${GREEN}当前分支: $current_branch${NC}"
  
    # 分支对比
    echo ""
    echo -e "${YELLOW}分支状态:${NC}"
    git log --oneline --graph --all --decorate -10
  
    # 未提交的更改
    echo ""
    echo -e "${YELLOW}工作区状态:${NC}"
    git status --short
  
    # 最近提交
    echo ""
    echo -e "${YELLOW}最近提交:${NC}"
    git log --oneline -5
  
    # 待推送的提交
    local ahead=$(git rev-list --count HEAD..origin/$current_branch 2>/dev/null || echo "0")
    local behind=$(git rev-list --count origin/$current_branch..HEAD 2>/dev/null || echo "0")
  
    if [ "$ahead" -gt 0 ] || [ "$behind" -gt 0 ]; then
        echo ""
        echo -e "${YELLOW}远程同步:${NC}"
        echo "领先远程: $ahead 个提交"
        echo "落后远程: $behind 个提交"
    fi
}

# 清理已合并分支
cleanup_branches() {
    check_git_repo
  
    print_step "清理已合并的分支..."
  
    # 更新远程信息
    git fetch --prune
  
    # 获取已合并的分支
    local merged_branches=$(git branch --merged develop | grep -v "develop" | grep -v "main" | grep -v "*" | sed 's/^[ \t]*//')
  
    if [ -z "$merged_branches" ]; then
        print_success "✅ 没有需要清理的分支"
        return
    fi
  
    echo "以下分支将被删除:"
    echo "$merged_branches"
    echo ""
  
    read -p "确认删除？(y/n): " -n 1 -r
    echo
    if [[ ! $REPLY =~ ^[Yy]$ ]]; then
        print_info "操作取消"
        return
    fi
  
    # 删除分支
    echo "$merged_branches" | xargs -I {} git branch -d {}
  
    print_success "✅ 分支清理完成"
}

# 快速切换分支
switch_branch() {
    check_git_repo
  
    if [ -z "$1" ]; then
        # 显示可用分支
        echo -e "${CYAN}可用分支:${NC}"
        git branch -a | grep -v HEAD
        echo ""
        read -p "输入分支名: " branch_name
    else
        branch_name="$1"
    fi
  
    # 检查分支是否存在
    if git show-ref --verify --quiet "refs/heads/$branch_name"; then
        git checkout "$branch_name"
        print_success "✅ 切换到分支: $branch_name"
    elif git show-ref --verify --quiet "refs/remotes/origin/$branch_name"; then
        # 远程分支存在，创建本地跟踪分支
        git checkout -b "$branch_name" "origin/$branch_name"
        print_success "✅ 创建并切换到分支: $branch_name"
    else
        print_error "分支不存在: $branch_name"
        return 1
    fi
}

# 美化日志查看
show_log() {
    check_git_repo
  
    echo -e "${CYAN}📜 提交历史${NC}"
    echo "========================"
  
    git log \
        --graph \
        --all \
        --decorate \
        --oneline \
        --color=always \
        -20 \
        | head -20
}

# 主函数
main() {
    local command="$1"
    local argument="$2"
  
    case "$command" in
        "start")
            start_feature "$argument"
            ;;
        "finish")
            finish_feature
            ;;
        "update")
            update_local
            ;;
        "status")
            show_status
            ;;
        "cleanup")
            cleanup_branches
            ;;
        "switch")
            switch_branch "$argument"
            ;;
        "log")
            show_log
            ;;
        "help"|"")
            show_help
            ;;
        *)
            print_error "未知命令: $command"
            show_help
            exit 1
            ;;
    esac
}

# 运行主函数
main "$@"
```

### **3. Git Bash部署脚本** (`scripts/deploy.sh`)

```bash
#!/bin/bash
# Git Bash专用部署脚本

echo "🚀 Phase1 MVP 部署 (Git Bash)"
echo "========================"

# 颜色定义
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
RED='\033[0;31m'
CYAN='\033[0;36m'
NC='\033[0m'

print_step() { echo -e "${CYAN}🔸 $1${NC}"; }
print_success() { echo -e "${GREEN}✅ $1${NC}"; }
print_warning() { echo -e "${YELLOW}⚠️  $1${NC}"; }
print_error() { echo -e "${RED}❌ $1${NC}"; }

# 检查Python环境
check_python() {
    print_step "检查Python环境..."
  
    if ! command -v python &> /dev/null && ! command -v python3 &> /dev/null; then
        print_error "Python未安装"
        echo "请安装Python 3.10+ 并确保在PATH中"
        return 1
    fi
  
    # 设置python命令
    if command -v python3 &> /dev/null; then
        PYTHON_CMD="python3"
    elif command -v python &> /dev/null; then
        PYTHON_CMD="python"
    fi
  
    local version=$($PYTHON_CMD --version 2>&1)
    print_success "$version"
    return 0
}

# 安装依赖
install_deps() {
    print_step "安装Python依赖..."
  
    if [ ! -f "requirements.txt" ]; then
        print_warning "未找到requirements.txt，跳过依赖安装"
        return 0
    fi
  
    $PYTHON_CMD -m pip install --upgrade pip
    $PYTHON_CMD -m pip install -r requirements.txt
  
    if [ $? -eq 0 ]; then
        print_success "依赖安装完成"
    else
        print_error "依赖安装失败"
        return 1
    fi
}

# 运行测试
run_tests() {
    print_step "运行基本测试..."
  
    # 安装pytest如果不存在
    $PYTHON_CMD -m pip install pytest -q
  
    # 运行核心测试
    print_info "运行核心模块测试..."
    $PYTHON_CMD -m pytest tests/test_core.py -v
  
    # 运行数据处理测试
    if [ -f "tests/test_data_processing.py" ]; then
        print_info "运行数据处理测试..."
        $PYTHON_CMD -m pytest tests/test_data_processing.py -v --tb=short
    fi
  
    # 运行预测模块测试
    if [ -f "tests/test_forecasting.py" ]; then
        print_info "运行预测模块测试..."
        $PYTHON_CMD -m pytest tests/test_forecasting.py -v --tb=short
    fi
}

# 检查Docker
check_docker() {
    print_step "检查Docker环境..."
  
    if ! command -v docker &> /dev/null; then
        print_warning "Docker未安装，跳过容器化部署"
        echo "如需Docker支持，请安装Docker Desktop for Windows"
        return 0
    fi
  
    local docker_version=$(docker --version)
    print_success "$docker_version"
  
    # 检查Docker运行状态
    if docker info &> /dev/null; then
        print_success "Docker服务运行正常"
      
        # 如果存在Dockerfile，提供构建命令
        if [ -f "Dockerfile" ]; then
            echo ""
            echo -e "${CYAN}🐳 Docker构建命令:${NC}"
            echo "  docker build -t lreso-phase1:latest ."
            echo "  docker-compose up -d"
            echo ""
        fi
    else
        print_warning "Docker服务未运行"
    fi
}

# 检查API服务
check_api() {
    print_step "检查API服务..."
  
    if [ -f "src/interfaces/api_server.py" ]; then
        print_success "API服务模块存在"
        echo ""
        echo -e "${CYAN}🌐 启动API服务:${NC}"
        echo "  $PYTHON_CMD src/interfaces/api_server.py"
        echo "  或: docker-compose up -d"
        echo ""
    else
        print_info "未找到API服务模块"
    fi
}

# 检查数据文件
check_data() {
    print_step "检查数据文件..."
  
    if [ -d "data/sample" ]; then
        local sample_count=$(find data/sample -name "*.csv" -o -name "*.json" 2>/dev/null | wc -l)
        print_success "找到 $sample_count 个样本文件"
    else
        print_warning "未找到样本数据目录"
    fi
}

# 主部署流程
main() {
    echo -e "${CYAN}开始部署流程...${NC}"
    echo ""
  
    # 1. 检查Python
    if ! check_python; then
        print_error "Python检查失败，部署中止"
        exit 1
    fi
  
    # 2. 安装依赖
    if ! install_deps; then
        print_warning "依赖安装有问题，继续部署..."
    fi
  
    echo ""
    echo -e "${CYAN}🧪 测试阶段${NC}"
    echo "========================"
  
    # 3. 运行测试
    run_tests
  
    echo ""
    echo -e "${CYAN}🔧 环境检查${NC}"
    echo "========================"
  
    # 4. 检查Docker
    check_docker
  
    # 5. 检查API
    check_api
  
    # 6. 检查数据
    check_data
  
    echo ""
    echo -e "${CYAN}🚀 部署总结${NC}"
    echo "========================"
  
    echo -e "${GREEN}✅ 基本部署检查完成${NC}"
    echo ""
    echo -e "${CYAN}📋 下一步建议:${NC}"
    echo "1. 验证环境: $PYTHON_CMD -c \"import sys; print('Python版本:', sys.version[:5])\""
    echo "2. 测试完整流程: $PYTHON_CMD main.py --test"
    echo "3. 启动开发服务: $PYTHON_CMD src/interfaces/api_server.py"
    echo "4. 或使用Docker: docker-compose up -d"
    echo ""
    echo -e "${YELLOW}💡 提示:${NC}"
    echo "- 确保Git Bash以管理员身份运行（如果需要访问特定端口）"
    echo "- Windows防火墙可能阻止端口访问"
    echo "- 使用 Ctrl+C 停止运行的服务"
  
    echo ""
    read -p "是否要启动API服务？(y/n): " -n 1 -r
    echo
    if [[ $REPLY =~ ^[Yy]$ ]] && [ -f "src/interfaces/api_server.py" ]; then
        print_step "启动API服务..."
        $PYTHON_CMD src/interfaces/api_server.py
    fi
}

# 运行主函数
main
```

### **4. 环境检查脚本** (`scripts/check-env.sh`)

```bash
#!/bin/bash
# Git Bash环境检查脚本

echo "🔍 Git Bash环境检查"
echo "========================"

check_tool() {
    local tool=$1
    local name=$2
  
    if command -v $tool &> /dev/null; then
        local version=$($tool --version 2>&1 | head -1)
        echo -e "✅ $name: $version"
        return 0
    else
        echo -e "❌ $name: 未安装"
        return 1
    fi
}

echo ""
echo "📦 基础工具检查:"
echo "----------------"

check_tool git "Git"
check_tool python "Python"
check_tool python3 "Python3"
check_tool pip "pip"
check_tool docker "Docker"
check_tool docker-compose "Docker Compose"

echo ""
echo "🔧 Git配置检查:"
echo "----------------"

# Git配置
if [ -d ".git" ]; then
    echo -e "✅ Git仓库: 已初始化"
    echo -e "   当前分支: $(git branch --show-current)"
    echo -e "   用户名称: $(git config user.name)"
    echo -e "   用户邮箱: $(git config user.email)"
else
    echo -e "❌ Git仓库: 未初始化"
fi

echo ""
echo "📁 项目结构检查:"
echo "----------------"

# 目录检查
check_dir() {
    if [ -d "$1" ]; then
        echo -e "✅ $1: 存在"
    else
        echo -e "❌ $1: 缺失"
    fi
}

check_dir "src"
check_dir "src/core"
check_dir "src/data_processing"
check_dir "src/forecasting"
check_dir "src/optimization"
check_dir "tests"
check_dir "config"
check_dir "data"

echo ""
echo "📄 关键文件检查:"
echo "----------------"

# 文件检查
check_file() {
    if [ -f "$1" ]; then
        echo -e "✅ $1: 存在"
    else
        echo -e "❌ $1: 缺失"
    fi
}

check_file "requirements.txt"
check_file "main.py"
check_file "README.md"
check_file "Dockerfile"
check_file "docker-compose.yml"

echo ""
echo "🌐 网络检查:"
echo "----------------"

# 网络连接检查
if ping -c 1 -W 2 github.com &> /dev/null; then
    echo -e "✅ 网络连接: 正常"
else
    echo -e "⚠️  网络连接: 可能有问题"
fi

echo ""
echo "========================"
echo "💡 环境检查完成"
echo ""
echo "如果发现❌标记的问题，请先解决："
echo "1. 缺失工具: 安装对应软件"
echo "2. 缺失文件: 检查项目完整性"
echo "3. 配置问题: 运行 ./scripts/git-setup.sh"
```

---

## 📚 **Git Bash专用文档** (`docs/gitbash-guide.md`)

```markdown
# 🐚 Git Bash完全指南（Windows开发最佳选择）

## 🎯 为什么选择Git Bash？

### 优势：
1. **统一环境**：所有开发者使用相同的命令行环境
2. **Linux兼容**：可以使用大部分Linux命令
3. **Git原生**：Git工具链完整，无兼容问题
4. **开发友好**：与VSCode、PyCharm等IDE无缝集成

## 🚀 安装与配置

### 1. 安装Git for Windows
1. 访问 https://git-scm.com/download/win
2. 下载64位安装程序
3. 运行安装，**重要选项**：
   - ✅ 添加Git Bash到开始菜单
   - ✅ 在桌面创建快捷方式
   - ✅ 将Git添加到PATH环境变量
   - ✅ 使用VSCode作为默认编辑器（如果安装）
   - ✅ 启用文件系统缓存
   - ✅ 启用符号链接支持

### 2. 首次启动Git Bash
```bash
# 打开Git Bash，你会看到类似：
# Username@ComputerName MINGW64 ~
# $

# 测试命令
git --version
python --version  # 或 python3 --version
```

### 3. 基本配置

```bash
# 1. 设置你的信息（一次性）
git config --global user.name "你的名字"
git config --global user.email "你的邮箱@example.com"

# 2. 优化Git设置（防乱码）
git config --global core.autocrlf true      # Windows换行符处理
git config --global core.quotepath false    # 防中文乱码
git config --global credential.helper store # 保存密码

# 3. 设置别名（可选但推荐）
git config --global alias.co checkout
git config --global alias.br branch
git config --global alias.ci commit
git config --global alias.st status
```

## 📁 项目设置

### 1. 克隆项目

```bash
# 在Git Bash中
cd /c/Users/你的用户名/   # 进入用户目录
git clone https://github.com/团队/lreso.git
cd lreso
```

### 2. 运行设置脚本

```bash
# 首次设置
./scripts/git-setup.sh

# 环境检查
./scripts/check-env.sh
```

### 3. 设置快捷命令（推荐）

设置后，在Git Bash中可以直接使用：

```bash
lreso-start <任务名>    # 开始新功能
lreso-finish           # 完成任务
lreso-update           # 更新代码
lreso-status           # 查看状态
lreso-deploy           # 部署应用
```

## 🔄 日常开发流程

### 典型工作流

```bash
# 1. 开始新功能
lreso-start add-forecast-model

# 2. 编写代码（使用VSCode或PyCharm）
#    - 编辑文件
#    - 运行测试
#    - 调试代码

# 3. 提交更改
git add .
git commit -m "添加预测模型 [phase:1]"

# 4. 完成任务
lreso-finish

# 5. 更新代码（每天开始）
lreso-update
```

### Git Bash常用命令

```bash
# 文件操作（与Linux相同）
ls -la          # 查看文件
cat README.md   # 查看文件内容
cp file1 file2  # 复制文件
rm -rf dir      # 删除目录

# 文本处理
grep "pattern" file.txt   # 搜索文本
find . -name "*.py"       # 查找文件

# 进程管理
ps aux          # 查看进程
kill -9 PID     # 结束进程

# 网络工具
curl https://api.example.com  # HTTP请求
wget https://example.com/file.zip  # 下载文件
```

## 🛠️ Git Bash实用技巧

### 1. 标签页和工作区

```bash
# Git Bash支持多标签页
# 右键标题栏 → 新建标签页

# 分割窗口
# Alt + Shift + -   # 水平分割
# Alt + Shift + +   # 垂直分割
```

### 2. 命令历史

```bash
# 搜索历史命令
Ctrl + R        # 反向搜索
↑ / ↓           # 上下浏览历史
history         # 查看完整历史
!git            # 执行最近以git开头的命令
```

### 3. 自动补全

```bash
# Git Bash支持自动补全
# Tab键补全文件/目录名
# 两次Tab显示所有选项
```

### 4. 复制粘贴

```bash
# Windows方式：
Ctrl + Insert    # 复制
Shift + Insert   # 粘贴

# 或鼠标：
左键选择文本 → 自动复制
右键 → 粘贴
```

## ⚠️ 常见问题解决

### 1. "bash: ./script.sh: Permission denied"

```bash
# 给脚本添加执行权限
chmod +x script.sh

# 或直接使用bash运行
bash script.sh
```

### 2. 中文显示乱码

```bash
# 设置字符编码
export LANG=zh_CN.UTF-8
export LC_ALL=zh_CN.UTF-8

# 永久设置：编辑 ~/.bashrc
echo 'export LANG=zh_CN.UTF-8' >> ~/.bashrc
echo 'export LC_ALL=zh_CN.UTF-8' >> ~/.bashrc
source ~/.bashrc
```

### 3. Git推送速度慢

```bash
# 启用Git压缩
git config --global core.compression 9

# 增加缓冲区
git config --global http.postBuffer 524288000
```

### 4. Python虚拟环境问题

```bash
# 创建venv（推荐）
python -m venv venv

# 激活（Git Bash）
source venv/Scripts/activate

# 注意：在Git Bash中使用source，而不是.\venv\Scripts\activate
```

### 5. 文件路径问题

```bash
# Git Bash中使用Linux风格路径
/c/Users/你的用户名/   # 对应 C:\Users\你的用户名\

# 转换Windows路径到Git Bash路径
echo "C:\Users\name" | sed 's/\\/\//g;s/^C:/\/c/'
# 输出: /c/Users/name
```

## 🔗 IDE集成

### VSCode集成

1. 安装VSCode：https://code.visualstudio.com/
2. 打开项目：`code .`
3. 设置终端为Git Bash：
   ```json
   // settings.json
   {
     "terminal.integrated.defaultProfile.windows": "Git Bash",
     "terminal.integrated.profiles.windows": {
       "Git Bash": {
         "path": "C:\\Program Files\\Git\\bin\\bash.exe",
         "icon": "terminal-bash"
       }
     }
   }
   ```

### PyCharm集成

1. 设置终端：File → Settings → Tools → Terminal
2. Shell路径：`"C:\Program Files\Git\bin\bash.exe"`
3. 参数：`-l -i`（保持交互式登录shell）

## 📊 性能优化

### 1. 加速Git操作

```bash
# 启用文件系统监控
git config --global core.fscache true

# 预加载索引
git config --global core.preloadindex true

# 并行获取
git config --global fetch.parallel 8
```

### 2. 减少内存使用

```bash
# 限制Git内存
git config --global core.packedGitLimit 512m
git config --global core.packedGitWindowSize 512m

# 清理Git缓存
git gc --aggressive
```

### 3. 网络优化

```bash
# 使用SSH代替HTTPS
git remote set-url origin git@github.com:团队/lreso.git

# 或配置代理
git config --global http.proxy http://proxy.example.com:8080
```

## 🎯 最佳实践清单

### 每天开始：

1. 打开Git Bash
2. `cd /c/path/to/lreso`
3. `lreso-update`
4. `lreso-status`

### 提交代码前：

1. `git status` 检查更改
2. `git diff` 查看差异
3. `./scripts/deploy.sh` 运行测试
4. `git commit -m "描述 [phase:1]"`

### 遇到问题：

1. 运行 `./scripts/check-env.sh`
2. 查看 `docs/gitbash-guide.md`
3. 搜索错误信息
4. 询问队友

---

**记住**：Git Bash是你的开发利器，掌握它能极大提升效率！

```

---

## 🚀 **执行清单（Git Bash版）**

### **首次项目设置**：
```bash
# 1. 打开Git Bash
# 2. 进入项目目录（使用Linux风格路径）
cd /c/Users/你的用户名/projects/lreso

# 3. 运行环境设置
./scripts/git-setup.sh

# 4. 添加远程仓库
git remote add origin https://github.com/团队/lreso.git

# 5. 首次提交
git add .
git commit -m "初始提交 [phase:1]"
git push -u origin main

# 6. 创建开发分支
git checkout -b develop
git push -u origin develop

# 7. 重启Git Bash使别名生效
# 关闭后重新打开Git Bash
```

### **新团队成员加入**：

```bash
# 1. 打开Git Bash
# 2. 克隆项目
git clone https://github.com/团队/lreso.git
cd lreso

# 3. 运行设置脚本
./scripts/git-setup.sh

# 4. 检查环境
./scripts/check-env.sh

# 5. 验证设置
lreso-status
```

### **日常开发**：

```bash
# 早上开始工作
lreso-update

# 开发新功能
lreso-start fix-bug-123
# ... 编写代码 ...
git add .
git commit -m "修复bug [phase:1]"
lreso-finish

# 查看状态
lreso-status

# 部署测试
lreso-deploy
```

---

## 📊 **Git Bash优势总结**

### **为什么选择Git Bash方案**：

1. **单一套脚本**：只需一套.sh脚本，维护简单
2. **Linux兼容**：团队成员有Linux经验时无缝切换
3. **无PowerShell问题**：避免执行策略、权限问题
4. **开发友好**：与所有IDE完美集成
5. **团队统一**：所有成员使用相同环境，减少"在我机器上可以"的问题

### **核心文件**：

- `scripts/git-setup.sh` - **一键环境配置**
- `scripts/git-workflow.sh` - **核心开发工具**
- `scripts/deploy.sh` - **一键部署**
- `docs/gitbash-guide.md` - **详细使用指南**

### **团队要求**：

1. **统一安装**：所有成员安装Git for Windows（带Git Bash）
2. **统一使用**：开发时都使用Git Bash终端
3. **统一流程**：都使用提供的脚本工具

这个方案特别适合希望简化配置、统一开发环境的小团队。需要我为您创建团队培训材料或演示视频脚本吗？
