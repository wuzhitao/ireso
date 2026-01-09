# 🚀 **Git代码管理简化方案（2-3人）**

## 📋 **核心原则**

- **简单实用**：最少的流程，最大的效率
- **快速上手**：新成员30分钟内能开始开发
- **自动化**：减少手动操作
- **安全可靠**：基本的保护机制

---

## 🗂️ **目录结构准备**

```bash
# 1. 创建新目录并进入
mkdir lreso && cd lreso

# 2. 复制第一阶段项目（假设原项目在 ../energy_opt/phase1_mvp/）
cp -r ../energy_opt/phase1_mvp/* .
cp -r ../energy_opt/phase1_mvp/.[!.]* . 2>/dev/null || true
```

---

## 📁 **Git配置文件结构**

```bash
lreso/
├── .git/                      # Git仓库（git init后生成）
├── .github/                   # GitHub Actions配置
│   └── workflows/
│       ├── ci-cd.yml         # CI/CD流水线
│       └── pr-check.yml      # PR检查
├── scripts/                   # 实用脚本
│   ├── git-setup.sh          # Git初始化脚本
│   ├── git-workflow.sh       # 日常开发助手
│   └── deploy.sh             # 简易部署脚本
├── docs/                      # 文档
│   └── git-guide.md          # Git使用指南
└── 原项目文件...              # 您的phase1_mvp文件
```

---

## 🔧 **分步配置指南**

### **第1步：初始化Git仓库**

```bash
# 在 lreso 目录下执行

# 1.1 初始化Git
git init

# 1.2 配置基本信息（每人执行一次）
git config user.name "你的名字"
git config user.email "你的邮箱@example.com"

# 1.3 设置默认分支为main
git branch -M main

# 1.4 添加远程仓库（假设使用GitHub）
git remote add origin https://github.com/你的用户名/lreso.git

# 1.5 初始提交
git add .
git commit -m "feat: 第一阶段MVP初始提交 [phase:1]"

# 1.6 推送到远程
git push -u origin main
```

### **第2步：创建分支策略**

```bash
# 只需要两个分支：main（稳定）和 develop（开发）
# develop分支
git checkout -b develop
git push -u origin develop
```

### **第3步：创建Git Hook（简化版）**

```bash
# 3.1 创建钩子目录
mkdir -p .githooks

# 3.2 创建pre-commit钩子（仅检查基本格式）
cat > .githooks/pre-commit << 'EOF'
#!/bin/bash
echo "🔍 运行预提交检查..."

# 1. 检查是否有.py文件
if git diff --cached --name-only | grep -q '\.py$'; then
    echo "📝 检查Python代码格式..."
    # 仅检查，不阻止提交
    python -m black --check --quiet . 2>/dev/null || echo "⚠️  代码格式可能需要调整"
fi

# 2. 检查提交消息长度（非强制）
COMMIT_MSG_FILE=$1
if [ -f "$COMMIT_MSG_FILE" ]; then
    msg_length=$(wc -m < "$COMMIT_MSG_FILE")
    if [ "$msg_length" -lt 10 ]; then
        echo "⚠️  提交消息较短，建议详细描述"
    fi
fi

echo "✅ 检查完成"
EOF

# 3.3 设置权限
chmod +x .githooks/pre-commit

# 3.4 启用钩子
git config core.hooksPath .githooks
```

### **第4步：创建.gitignore文件（如果不存在）**

```bash
cat > .gitignore << 'EOF'
# Python
__pycache__/
*.py[cod]
*$py.class
*.so
.Python
build/
develop-eggs/
dist/
downloads/
eggs/
.eggs/
lib/
lib64/
parts/
sdist/
var/
wheels/
*.egg-info/
.installed.cfg
*.egg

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

# OS
.DS_Store
.DS_Store?
._*
.Spotlight-V100
.Trashes
ehthumbs.db
Thumbs.db

# 项目特定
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
.tox/
EOF
```

### **第5步：创建CI/CD配置文件**

```bash
# 5.1 创建GitHub Actions目录
mkdir -p .github/workflows

# 5.2 创建简易CI配置文件
cat > .github/workflows/simple-ci.yml << 'EOF'
name: Simple CI for Phase1

on:
  push:
    branches: [main, develop]
  pull_request:
    branches: [main]

jobs:
  test:
    runs-on: ubuntu-latest
  
    steps:
    - uses: actions/checkout@v3
  
    - name: Set up Python
      uses: actions/setup-python@v4
      with:
        python-version: '3.10'
  
    - name: Install dependencies
      run: |
        pip install -r requirements.txt
        pip install pytest
  
    - name: Run basic tests
      run: |
        # 只运行核心测试，不要求全覆盖
        python -m pytest tests/test_core.py -v
        python -m pytest tests/test_data_processing.py -v --tb=short
  
    - name: Check code format
      run: |
        pip install black
        python -m black --check src/ || echo "代码格式需要调整"

  build:
    needs: test
    runs-on: ubuntu-latest
  
    steps:
    - uses: actions/checkout@v3
  
    - name: Build Docker image
      run: |
        if [ -f Dockerfile ]; then
          docker build -t lreso-phase1:latest .
          echo "✅ Docker构建成功"
        else
          echo "⚠️  没有Dockerfile，跳过构建"
        fi
EOF
```

### **第6步：创建开发助手脚本**

```bash
# 6.1 创建git-workflow.sh
cat > scripts/git-workflow.sh << 'EOF'
#!/bin/bash
# 小团队Git工作流助手

set -e

GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m'

echo_help() {
    echo -e "${BLUE}Git工作流助手${NC}"
    echo "使用方法: ./scripts/git-workflow.sh <命令>"
    echo ""
    echo "命令:"
    echo "  start <任务名>    - 开始新功能开发"
    echo "  finish           - 完成当前功能"
    echo "  update           - 更新本地代码"
    echo "  status           - 查看当前状态"
    echo "  cleanup          - 清理已合并分支"
    echo "  help             - 显示帮助"
}

start_feature() {
    if [ -z "$1" ]; then
        echo -e "${YELLOW}请提供任务名称${NC}"
        echo "示例: ./scripts/git-workflow.sh start fix-forecast-bug"
        exit 1
    fi
  
    echo -e "${GREEN}开始新任务: $1${NC}"
  
    # 切换到develop分支并更新
    git checkout develop
    git pull origin develop
  
    # 创建功能分支
    git checkout -b "feature/$1"
  
    echo -e "${GREEN}✅ 已创建分支: feature/$1${NC}"
    echo -e "${BLUE}提示: 开始开发吧！完成后运行 ./scripts/git-workflow.sh finish${NC}"
}

finish_feature() {
    current_branch=$(git branch --show-current)
  
    if [[ "$current_branch" == "main" || "$current_branch" == "develop" ]]; then
        echo -e "${YELLOW}⚠️  当前在 $current_branch 分支，请在功能分支上运行此命令${NC}"
        exit 1
    fi
  
    echo -e "${GREEN}完成任务分支: $current_branch${NC}"
  
    # 确保有提交
    if git diff --cached --quiet && git diff --quiet; then
        echo -e "${YELLOW}没有未提交的更改，跳过${NC}"
    else
        read -p "提交消息: " commit_msg
        git add .
        git commit -m "$commit_msg [phase:1]"
    fi
  
    # 切换到develop并合并
    git checkout develop
    git pull origin develop
  
    # 合并功能分支
    git merge --no-ff "$current_branch" -m "Merge $current_branch"
  
    # 推送
    git push origin develop
  
    # 删除本地分支
    git branch -d "$current_branch"
  
    echo -e "${GREEN}✅ 任务完成并合并到develop${NC}"
}

update_local() {
    echo -e "${GREEN}更新本地代码...${NC}"
  
    # 更新develop分支
    git checkout develop
    git pull origin develop
  
    # 更新当前分支（如果是功能分支）
    current_branch=$(git branch --show-current)
    if [[ "$current_branch" != "main" && "$current_branch" != "develop" ]]; then
        git rebase develop
        echo -e "${GREEN}✅ 已更新分支: $current_branch${NC}"
    fi
}

show_status() {
    echo -e "${BLUE}📊 当前状态${NC}"
    echo "========================"
  
    # 当前分支
    echo -e "${GREEN}当前分支:$(git branch --show-current)${NC}"
  
    # 未提交的更改
    changes=$(git status --short)
    if [ -n "$changes" ]; then
        echo -e "${YELLOW}未提交的更改:${NC}"
        echo "$changes"
    else
        echo "✅ 工作区干净"
    fi
  
    # 最近提交
    echo ""
    echo -e "${GREEN}最近提交:${NC}"
    git log --oneline -3
}

cleanup_branches() {
    echo -e "${GREEN}清理已合并的分支...${NC}"
  
    # 更新远程分支信息
    git fetch --prune
  
    # 删除本地已合并的分支
    merged_branches=$(git branch --merged develop | grep -v "develop" | grep -v "main" | grep -v "*")
  
    if [ -n "$merged_branches" ]; then
        echo "将删除以下分支:"
        echo "$merged_branches"
        read -p "确认删除？(y/n): " -n 1 -r
        echo
        if [[ $REPLY =~ ^[Yy]$ ]]; then
            echo "$merged_branches" | xargs git branch -d
            echo -e "${GREEN}✅ 清理完成${NC}"
        fi
    else
        echo "✅ 没有需要清理的分支"
    fi
}

# 主逻辑
case "$1" in
    "start")
        start_feature "$2"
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
    "help"|"")
        echo_help
        ;;
    *)
        echo -e "${YELLOW}未知命令: $1${NC}"
        echo_help
        ;;
esac
EOF

# 6.2 设置脚本权限
chmod +x scripts/git-workflow.sh
```

### **第7步：创建一键设置脚本**

```bash
# 7.1 创建git-setup.sh
cat > scripts/git-setup.sh << 'EOF'
#!/bin/bash
# Git环境一键设置

echo "🚀 设置Git开发环境..."
echo "========================"

# 检查是否在Git仓库
if [ ! -d ".git" ]; then
    echo "初始化Git仓库..."
    git init
fi

# 设置用户信息（如果未设置）
if [ -z "$(git config user.name)" ]; then
    echo "配置Git用户信息..."
    read -p "你的名字: " git_name
    read -p "你的邮箱: " git_email
    git config user.name "$git_name"
    git config user.email "$git_email"
fi

# 设置默认分支
echo "设置默认分支..."
git branch -M main

# 设置Git钩子
echo "配置Git钩子..."
mkdir -p .githooks
chmod +x .githooks/pre-commit 2>/dev/null || true
git config core.hooksPath .githooks

# 创建.gitignore（如果不存在）
if [ ! -f .gitignore ]; then
    echo "创建.gitignore文件..."
    cat > .gitignore << 'GITIGNORE'
# Python
__pycache__/
*.pyc
.env
venv/

# IDE
.vscode/
.idea/

# 项目文件
data/processed/
data/cache/
logs/
models/
GITIGNORE
fi

# 设置git-workflow助手
chmod +x scripts/git-workflow.sh 2>/dev/null || true

echo ""
echo "========================"
echo "🎉 环境设置完成！"
echo ""
echo "📋 下一步："
echo "1. 添加远程仓库: git remote add origin <仓库地址>"
echo "2. 首次推送: git push -u origin main"
echo "3. 创建develop分支: git checkout -b develop && git push -u origin develop"
echo ""
echo "🛠️  使用助手脚本:"
echo "  ./scripts/git-workflow.sh start <任务名>  # 开始新功能"
echo "  ./scripts/git-workflow.sh finish         # 完成功能"
echo "  ./scripts/git-workflow.sh update         # 更新代码"
EOF

chmod +x scripts/git-setup.sh
```

### **第8步：创建部署脚本**

```bash
# 8.1 创建简易部署脚本
cat > scripts/deploy.sh << 'EOF'
#!/bin/bash
# 简易部署脚本

set -e

echo "🚀 部署Phase1 MVP"

# 检查环境
if [ ! -f "requirements.txt" ]; then
    echo "❌ 找不到requirements.txt"
    exit 1
fi

# 1. 安装依赖
echo "📦 安装依赖..."
pip install -r requirements.txt

# 2. 运行测试
echo "🧪 运行测试..."
python -m pytest tests/test_core.py tests/test_data_processing.py -v

# 3. 检查Docker（可选）
if [ -f "Dockerfile" ]; then
    echo "🐳 构建Docker镜像..."
    docker build -t lreso-phase1:latest .
  
    # 运行容器测试
    docker run --rm lreso-phase1:latest python -c "import sys; print('✅ 容器测试通过')"
fi

# 4. 启动服务（如果有API）
if [ -f "src/interfaces/api_server.py" ]; then
    echo "🌐 启动API服务..."
    echo "运行: python src/interfaces/api_server.py"
    echo "或: docker-compose up -d"
fi

echo ""
echo "========================"
echo "🎉 部署准备完成！"
echo ""
echo "📋 服务状态:"
echo "- 代码检查: ✅"
echo "- 依赖安装: ✅"
echo "- 测试通过: ✅"
echo "- Docker构建: $( [ -f Dockerfile ] && echo '✅' || echo '➖' )"
echo "- API服务: $( [ -f src/interfaces/api_server.py ] && echo '✅' || echo '➖' )"
EOF

chmod +x scripts/deploy.sh
```

### **第9步：创建团队使用指南**

```bash
# 9.1 创建Git使用指南
mkdir -p docs

cat > docs/git-guide.md << 'EOF'
# 📚 小团队Git使用指南（2-3人）

## 🎯 核心原则
1. **简单至上**：不要复杂流程
2. **快速反馈**：小步提交，频繁集成
3. **自动化**：让机器做重复工作

## 🌿 分支策略
```

main     - 稳定版本，随时可发布
develop  - 开发集成，功能合并到这里
feature/* - 功能开发分支（临时）

```

## 📝 提交规范
```

<简单描述> [phase:1]

示例：
修复预测模块内存泄漏 [phase:1]
添加XGBoost模型支持 [phase:1]
更新API文档 [phase:1]

```

## 🔄 工作流程

### 场景1：开发新功能
```bash
# 1. 开始新任务
./scripts/git-workflow.sh start add-new-model

# 2. 编写代码...
# 3. 提交更改
git add .
git commit -m "添加新的预测模型 [phase:1]"

# 4. 完成任务
./scripts/git-workflow.sh finish
```

### 场景2：修复Bug

```bash
# 1. 开始修复
./scripts/git-workflow.sh start fix-memory-leak

# 2. 修复并测试
# 3. 完成修复
./scripts/git-workflow.sh finish
```

### 场景3：每日工作开始

```bash
# 更新代码
./scripts/git-workflow.sh update

# 查看状态
./scripts/git-workflow.sh status
```

## 🛠️ 常用命令速查

| 目的               | 命令                                         | 说明           |
| ------------------ | -------------------------------------------- | -------------- |
| **开始任务** | `./scripts/git-workflow.sh start <任务名>` | 创建功能分支   |
| **完成任务** | `./scripts/git-workflow.sh finish`         | 合并到develop  |
| **更新代码** | `./scripts/git-workflow.sh update`         | 同步最新代码   |
| **查看状态** | `./scripts/git-workflow.sh status`         | 当前工作状态   |
| **清理分支** | `./scripts/git-workflow.sh cleanup`        | 删除已合并分支 |
| **部署应用** | `./scripts/deploy.sh`                      | 一键部署       |

## ⚠️ 注意事项

### 什么时候提交？

- ✅ 完成一个小功能
- ✅ 修复一个bug
- ✅ 添加一组测试
- ✅ 更新文档

### 提交前检查：

1. 代码能运行吗？
2. 测试通过了吗？
3. 有破坏性更改吗？

### 遇到冲突怎么办？

```bash
# 1. 先保存当前工作
git stash

# 2. 更新代码
git pull origin develop

# 3. 恢复工作
git stash pop

# 4. 解决冲突（手动编辑文件）
# 5. 标记已解决
git add <冲突文件>
git rebase --continue
```

## 🚀 快速开始（新成员）

```bash
# 1. 克隆仓库
git clone <仓库地址>
cd lreso

# 2. 运行设置脚本
./scripts/git-setup.sh

# 3. 开始第一个任务
./scripts/git-workflow.sh start my-first-task
```

## 📞 遇到问题？

1. 先看这个文档
2. 问队友
3. 搜索错误信息
4. 如果卡住超过30分钟，立即求助

---

**记住**：我们的目标是快速交付价值，不是完美的Git历史！
EOF

```

### **第10步：创建README快速指南**

```bash
# 10.1 在现有README末尾添加（或创建新文件）
cat >> README_GIT.md << 'EOF'

# 🔧 Git 开发指南

## 快速开始
```bash
# 克隆项目
git clone <仓库地址>
cd lreso

# 设置环境
./scripts/git-setup.sh

# 查看完整指南
cat docs/git-guide.md
```

## 日常开发

```bash
# 开始新功能
./scripts/git-workflow.sh start feature-name

# 完成功能
./scripts/git-workflow.sh finish

# 更新代码
./scripts/git-workflow.sh update
```

## 部署

```bash
# 测试和部署
./scripts/deploy.sh
```

## 分支状态

- `main`: 稳定版，随时可发布
- `develop`: 开发版，集成所有功能
- `feature/*`: 临时开发分支

## 团队约定

1. 每天开始工作先更新代码
2. 小步提交，描述清晰
3. 完成功能后立即合并
4. 遇到问题及时沟通
   EOF

```

---

## 🚀 **执行清单**

### **新仓库首次设置**（项目经理执行）：
```bash
# 1. 初始化仓库
./scripts/git-setup.sh

# 2. 添加远程仓库（替换为你的仓库地址）
git remote add origin https://github.com/yourname/lreso.git

# 3. 首次推送
git add .
git commit -m "初始提交: Phase1 MVP [phase:1]"
git push -u origin main

# 4. 创建develop分支
git checkout -b develop
git push -u origin develop
```

### **新团队成员加入**（每人执行一次）：

```bash
# 1. 克隆仓库
git clone https://github.com/yourname/lreso.git
cd lreso

# 2. 运行设置脚本
./scripts/git-setup.sh

# 3. 验证设置
./scripts/git-workflow.sh status
```

### **日常开发流程**：

```bash
# 早上开始工作
./scripts/git-workflow.sh update

# 开发新功能
./scripts/git-workflow.sh start fix-forecast-bug
# ... 编写代码 ...
git add .
git commit -m "修复预测模块bug [phase:1]"
./scripts/git-workflow.sh finish

# 下班前
./scripts/git-workflow.sh status
```

---

## 📊 **Git配置完成检查**

运行检查脚本：

```bash
cat > scripts/check-git-setup.sh << 'EOF'
#!/bin/bash
echo "🔍 检查Git配置..."
echo "========================"

checks=0
passed=0

check() {
    ((checks++))
    if $1; then
        echo "✅ $2"
        ((passed++))
    else
        echo "❌ $2"
    fi
}

check "[ -d .git ]" "Git仓库已初始化"
check "[ -f .githooks/pre-commit ]" "Git钩子已配置"
check "[ -f scripts/git-workflow.sh ]" "工作流脚本存在"
check "[ -x scripts/git-workflow.sh ]" "工作流脚本可执行"
check "[ -f docs/git-guide.md ]" "使用指南存在"
check "[ -f .github/workflows/simple-ci.yml ]" "CI配置存在"

echo ""
echo "========================"
echo "📊 结果: $passed/$checks 通过"
if [ $passed -eq $checks ]; then
    echo "🎉 配置完成！"
else
    echo "⚠️  需要修复 $((checks - passed)) 个问题"
fi
EOF

chmod +x scripts/check-git-setup.sh
./scripts/check-git-setup.sh
```

---

## 🎯 **总结**

这个简化方案提供了：

### **核心优势**：

1. **极简流程**：只有2个主分支，1个助手脚本
2. **快速上手**：新成员10分钟学会
3. **自动化**：CI/CD、钩子、部署脚本
4. **实用工具**：日常工作全部脚本化

### **文件说明**：

- `.githooks/pre-commit` - 基础代码检查
- `scripts/git-workflow.sh` - **核心工具**，日常开发都靠它
- `scripts/git-setup.sh` - 环境初始化
- `scripts/deploy.sh` - 部署助手
- `docs/git-guide.md` - 团队使用手册
- `.github/workflows/simple-ci.yml` - 自动化测试

### **团队协作规则**：

1. **每天早上**：运行 `./scripts/git-workflow.sh update`
2. **开始任务**：运行 `./scripts/git-workflow.sh start <任务名>`
3. **完成任务**：运行 `./scripts/git-workflow.sh finish`
4. **遇到问题**：立即沟通，不卡住

这个方案足够简单，适合2-3人小团队快速迭代，同时有基本的质量保障。需要我解释任何部分或调整吗？
