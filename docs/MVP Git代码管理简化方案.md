# 🚀 **2-3人团队MVP Git代码管理简化方案**

## 📋 **核心设计原则**

### **极简工作流**：

```
main      - 稳定版本（随时可发布）
develop   - 开发分支（功能集成）
feature/* - 功能开发（临时分支）
```

### **最小流程**：

1. **开始功能** → `git checkout -b feature/xxx`
2. **开发提交** → `git add . && git commit -m "描述 [phase:1]"`
3. **完成功能** → `git checkout develop && git merge --no-ff feature/xxx`
4. **发布版本** → `git checkout main && git merge develop`

### **自动化支持**：

- 简单CI检查（可选）
- 部署脚本
- 团队协作脚本

---

## 🗂️ **Git配置实施步骤**

### **第1步：准备工作**

```bash
# 1. 创建新目录并进入
cd /d
mkdir -p ireso
cd ireso

# 2. 复制原项目所有文件（假设原项目在指定位置）
# 注意：Windows路径需要转换
cp -r "/d/MyWork/Code/Projects/源网荷储组合优化/energy_opt/phase1_mvp/." .

# 3. 或者如果原项目就在当前目录结构下，直接使用
# 假设你已经在这个目录：/d/MyWork/Code/Projects/源网荷储组合优化/energy_opt/phase1_mvp
# 那么只需：
cd "/d/MyWork/Code/Projects/源网荷储组合优化/energy_opt/phase1_mvp"
```

### **第2步：初始化Git仓库**

```bash
# 1. 初始化Git仓库
git init

# 2. 配置基础信息（每个成员执行一次）
git config user.name "你的名字"
git config user.email "你的邮箱@example.com"

# 3. 创建基础分支结构
git branch -M main
git checkout -b develop

# 4. 检查当前状态
git status
```

### **第3步：配置.gitignore（确保正确）**

```bash
# 检查现有的.gitignore，如果没有，创建一个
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

# 项目特定 - 重要：不要提交大型数据和模型
data/processed/
data/cache/
logs/
models/
*.zip

# 但是保留data/sample/下的示例数据（小文件可以提交）
# data/sample/ 目录下的文件可以提交，它们是示例

# 测试覆盖
.coverage
htmlcov/
.pytest_cache/
.tox/

# Jupyter Notebook
.ipynb_checkpoints/
*.ipynb

# 临时文件
temp/
tmp/
*.tmp
*.temp
EOF
```

### **第4步：分阶段添加文件到Git**

#### **阶段1：添加核心配置文件**

```bash
# 1. 添加所有配置文件
git add .gitignore
git add .env.example
git add Dockerfile
git add docker-compose.yml
git add Makefile
git add Makefile.bat
git add requirements.txt
git add __init__.py

# 2. 添加README文档
git add README.md
git add README_1.md

# 3. 提交第一阶段
git commit -m "feat: 添加项目基础配置和文档 [phase:1]"
```

#### **阶段2：添加配置文件目录**

```bash
# 1. 添加config目录（保留空目录结构）
git add config/__init__.py
git add config/base.yaml
git add config/forecasting.yaml
git add config/optimization.yaml

# 如果config目录下还有子目录，也需要添加
find config/ -name "*.yaml" -o -name "*.py" | xargs git add

# 2. 提交配置
git commit -m "feat: 添加配置文件 [phase:1]"
```

#### **阶段3：添加docs文档**

```bash
# 1. 添加docs目录下的所有文档文件
git add docs/

# 2. 提交文档
git commit -m "docs: 添加项目文档 [phase:1]"
```

#### **阶段4：添加src源代码**

```bash
# 1. 添加src根目录
git add src/__init__.py

# 2. 添加core模块
git add src/core/

# 3. 添加data_processing模块
git add src/data_processing/

# 4. 添加forecasting模块（注意排除临时文件）
# 先清理可能的缓存文件
find src/forecasting -name "__pycache__" -type d -exec rm -rf {} + 2>/dev/null || true
find src/forecasting -name "*.pyc" -delete
git add src/forecasting/

# 5. 添加optimization模块
find src/optimization -name "__pycache__" -type d -exec rm -rf {} + 2>/dev/null || true
find src/optimization -name "*.pyc" -delete
git add src/optimization/

# 6. 添加interfaces模块
git add src/interfaces/

# 7. 提交源代码
git commit -m "feat: 添加项目核心源代码 [phase:1]"
```

#### **阶段5：添加tests测试代码**

```bash
# 1. 清理测试目录缓存
find tests -name "__pycache__" -type d -exec rm -rf {} + 2>/dev/null || true
find tests -name "*.pyc" -delete

# 2. 添加所有测试文件
git add tests/

# 3. 提交测试代码
git commit -m "test: 添加测试套件 [phase:1]"
```

#### **阶段6：添加scripts脚本**

```bash
# 1. 添加scripts目录
git add scripts/

# 2. 提交脚本
git commit -m "feat: 添加实用脚本 [phase:1]"
```

#### **阶段7：添加examples示例**

```bash
# 1. 添加examples目录
git add examples/

# 2. 提交示例
git commit -m "docs: 添加使用示例 [phase:1]"
```

#### **阶段8：添加data目录（只添加示例数据）**

```bash
# 重要：只添加sample目录下的示例数据，不添加大型数据
# 1. 添加data/README.md
git add data/README.md

# 2. 添加data/sample/下的示例数据（文件较小）
# 注意：先检查文件大小，确保不会提交大型文件
find data/sample -type f -name "*.csv" -exec bash -c 'echo "文件: $1, 大小: $(wc -c < "$1") 字节"' _ {} \;
find data/sample -type f -name "*.json" -exec bash -c 'echo "文件: $1, 大小: $(wc -c < "$1") 字节"' _ {} \;

# 3. 添加sample目录下的所有文件（如果确认文件不大）
git add data/sample/

# 4. 提交示例数据
git commit -m "data: 添加示例数据集 [phase:1]"
```

#### **阶段9：添加main.py和其他根目录文件**

```bash
# 1. 添加主程序
git add main.py

# 2. 检查是否有遗漏的文件
git status

# 3. 如果有其他需要添加的文件
# git add 文件名

# 4. 提交最后一批文件
git commit -m "chore: 添加主程序和其他文件 [phase:1]"
```

### **第5步：创建.gitattributes（处理行尾符）**

```bash
# 创建.gitattributes文件，确保跨平台兼容性
cat > .gitattributes << 'EOF'
# 文本文件处理
*.py text eol=lf
*.sh text eol=lf
*.md text eol=lf
*.yaml text eol=lf
*.yml text eol=lf
*.txt text eol=lf
*.json text eol=lf

# Windows脚本特殊处理
*.bat text eol=crlf
*.ps1 text eol=crlf

# 二进制文件
*.png binary
*.jpg binary
*.pdf binary
*.zip binary

# 确保Git正确处理所有文件
* text=auto
EOF

# 添加到Git
git add .gitattributes
git commit -m "chore: 添加.gitattributes确保跨平台兼容性 [phase:1]"
```

### **第6步：设置远程仓库（GitHub/GitLab）**

```bash
# 1. 在GitHub/GitLab创建新仓库（假设仓库名为ireso-mvp）

# 2. 添加远程仓库（替换为你的仓库地址）
git remote add origin https://github.com/你的用户名/ireso-mvp.git

# 3. 推送到远程（首次推送需要-u参数）
git push -u origin main
git push -u origin develop

# 4. 验证推送成功
git remote -v
git branch -a
```

### **第7步：创建团队协作脚本**

```bash
# 创建简单的团队协作脚本
mkdir -p scripts/git

cat > scripts/git/simple-workflow.sh << 'EOF'
#!/bin/bash
# 极简Git工作流脚本

set -e

echo "🚀 极简Git工作流 v1.0"
echo "========================"

case "$1" in
    "start")
        if [ -z "$2" ]; then
            echo "用法: $0 start <任务名>"
            exit 1
        fi
        echo "开始新任务: $2"
        git checkout develop
        git pull origin develop
        git checkout -b "feature/$2"
        echo "✅ 已创建分支: feature/$2"
        ;;
      
    "finish")
        echo "完成当前任务..."
        current_branch=$(git branch --show-current)
      
        if [[ "$current_branch" == "main" || "$current_branch" == "develop" ]]; then
            echo "❌ 当前在 $current_branch 分支，请在功能分支运行"
            exit 1
        fi
      
        # 提交所有更改
        if ! git diff --quiet || ! git diff --cached --quiet; then
            read -p "提交消息: " msg
            git add .
            git commit -m "$msg [phase:1]"
        fi
      
        # 合并到develop
        git checkout develop
        git pull origin develop
        git merge --no-ff "$current_branch"
        git push origin develop
      
        # 删除分支
        git branch -d "$current_branch"
        echo "✅ 任务完成并合并到develop"
        ;;
      
    "update")
        echo "更新本地代码..."
        git checkout develop
        git pull origin develop
        echo "✅ 代码已更新"
        ;;
      
    "status")
        echo "📊 当前状态:"
        echo "分支: $(git branch --show-current)"
        echo ""
        echo "未提交更改:"
        git status --short
        ;;
      
    "cleanup")
        echo "清理已合并分支..."
        git fetch --prune
        git branch --merged develop | grep -v "develop" | grep -v "main" | xargs -I {} git branch -d {}
        echo "✅ 清理完成"
        ;;
      
    *)
        echo "可用命令:"
        echo "  start <任务名>  - 开始新功能"
        echo "  finish         - 完成任务"
        echo "  update         - 更新代码"
        echo "  status         - 查看状态"
        echo "  cleanup        - 清理分支"
        ;;
esac
EOF

# Windows批处理版本
cat > scripts/git/simple-workflow.bat << 'EOF'
@echo off
chcp 65001 >nul
echo 🚀 极简Git工作流 v1.0
echo ========================

if "%1"=="" goto show_help
if "%1"=="start" goto start_feature
if "%1"=="finish" goto finish_feature
if "%1"=="update" goto update_local
if "%1"=="status" goto show_status
if "%1"=="cleanup" goto cleanup_branches

:start_feature
if "%2"=="" (
    echo 用法: simple-workflow.bat start ^<任务名^>
    exit /b 1
)
echo 开始新任务: %2
git checkout develop
git pull origin develop
git checkout -b "feature/%2"
echo ✅ 已创建分支: feature/%2
goto :eof

:finish_feature
for /f "tokens=*" %%b in ('git branch --show-current') do set "current_branch=%%b"
if "!current_branch!"=="main" (
    echo ❌ 当前在main分支，请在功能分支运行
    exit /b 1
)
if "!current_branch!"=="develop" (
    echo ❌ 当前在develop分支，请在功能分支运行
    exit /b 1
)
git add .
set /p msg="提交消息: "
git commit -m "!msg! [phase:1]"
git checkout develop
git pull origin develop
git merge --no-ff "!current_branch!"
git push origin develop
git branch -d "!current_branch!"
echo ✅ 任务完成
goto :eof

:update_local
git checkout develop
git pull origin develop
echo ✅ 代码已更新
goto :eof

:show_status
echo 📊 当前状态:
git branch --show-current
echo.
echo 未提交更改:
git status --short
goto :eof

:cleanup_branches
git fetch --prune
echo ✅ 清理完成
goto :eof

:show_help
echo 可用命令:
echo   start ^<任务名^>  - 开始新功能
echo   finish         - 完成任务
echo   update         - 更新代码
echo   status         - 查看状态
echo   cleanup        - 清理分支
goto :eof
EOF

# 设置执行权限
chmod +x scripts/git/simple-workflow.sh

# 添加到Git
git add scripts/git/
git commit -m "feat: 添加极简Git工作流脚本 [phase:1]"
```

### **第8步：创建简易CI配置（可选）**

```bash
# 创建GitHub Actions配置文件
mkdir -p .github/workflows

cat > .github/workflows/simple-ci.yml << 'EOF'
name: Simple CI

on:
  push:
    branches: [main, develop]
  pull_request:
    branches: [main, develop]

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
        python -m pytest tests/core/ -v --tb=short
        python -m pytest tests/data_processing/ -v --tb=short
  
    - name: Check code format
      run: |
        pip install black
        python -m black --check src/ || echo "代码格式建议使用black格式化"
EOF

# 添加到Git
git add .github/
git commit -m "ci: 添加基础CI配置 [phase:1]"
```

### **第9步：创建部署脚本**

```bash
# 创建简易部署脚本
cat > scripts/deploy.sh << 'EOF'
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
EOF

# Windows版本
cat > scripts/deploy.bat << 'EOF'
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
EOF

chmod +x scripts/deploy.sh

# 添加到Git
git add scripts/deploy.*
git commit -m "feat: 添加部署脚本 [phase:1]"
```

### **第10步：团队使用指南**

```bash
# 创建团队使用指南
cat > TEAM_GUIDE.md << 'EOF'
# 🚀 2-3人团队Git工作指南

## 🌿 分支策略
```

main      - 稳定版本（生产就绪）
develop   - 开发分支（功能集成）
feature/* - 功能分支（临时）

```

## 🔄 工作流程

### 1. 开始新功能
```bash
# 方法1：使用脚本
./scripts/git/simple-workflow.sh start 功能名称

# 方法2：手动操作
git checkout develop
git pull origin develop
git checkout -b feature/功能名称
```

### 2. 开发与提交

```bash
# 编写代码...
git add .
git commit -m "功能描述 [phase:1]"

# 小步提交，描述清晰
# 必须包含 [phase:1] 标记
```

### 3. 完成任务

```bash
# 方法1：使用脚本
./scripts/git/simple-workflow.sh finish

# 方法2：手动操作
git checkout develop
git pull origin develop
git merge --no-ff feature/分支名称
git push origin develop
git branch -d feature/分支名称
```

### 4. 日常维护

```bash
# 更新代码
./scripts/git/simple-workflow.sh update

# 查看状态
./scripts/git/simple-workflow.sh status

# 清理分支
./scripts/git/simple-workflow.sh cleanup
```

## 📝 提交规范

```
<简单描述> [phase:1]

示例：
修复预测模块bug [phase:1]
添加用户认证功能 [phase:1]
更新API文档 [phase:1]
```

## 🛠️ 实用命令

### 开发相关

```bash
# 运行测试
python -m pytest tests/ -v

# 检查代码格式
python -m black --check src/

# 部署检查
./scripts/deploy.sh
```

### Git常用命令

```bash
# 查看状态
git status
git log --oneline -10

# 分支操作
git branch -a
git checkout 分支名

# 远程操作
git fetch
git pull
git push
```

## ⚠️ 注意事项

### 必须遵守

1. **每天开始先更新代码**：`git checkout develop && git pull`
2. **提交前运行测试**：确保不破坏现有功能
3. **小步提交**：每次提交完成一个明确的小目标
4. **及时合并**：功能完成后立即合并到develop

### 禁止行为

1. ❌ 直接在main分支开发
2. ❌ 提交大型二进制文件（>10MB）
3. ❌ 提交敏感信息（密码、密钥）
4. ❌ 长期不合并的分支

## 🆘 遇到问题

### 常见问题解决

```bash
# 1. 冲突解决
git stash
git pull origin develop
git stash pop
# 手动解决冲突后
git add .
git commit -m "解决冲突 [phase:1]"

# 2. 误操作恢复
git reflog  # 查看操作历史
git reset --hard HEAD@{1}  # 恢复到指定状态

# 3. 忘记提交消息格式
git commit --amend -m "正确的消息 [phase:1]"
```

### 寻求帮助

1. **自查**：运行 `./scripts/deploy.sh` 检查环境
2. **文档**：查看本项目文档
3. **团队**：在团队群中描述问题
4. **紧急**：联系技术负责人

## 📞 团队信息

| 角色       | 负责人 | 联系方式         |
| ---------- | ------ | ---------------- |
| 技术负责人 | 张三   | teams: @zhangsan |
| 开发人员   | 李四   | teams: @lisi     |
| 开发人员   | 王五   | teams: @wangwu   |

**团队频道**: #ireso-dev
**文档地址**: docs/ 目录
**代码仓库**: https://github.com/团队/ireso-mvp

```

---

## 🎯 最终Git状态检查

### **检查所有文件已提交**
```bash
# 1. 查看Git状态（应该显示干净）
git status

# 2. 查看提交历史
git log --oneline -10

# 3. 查看所有分支
git branch -a

# 4. 推送到远程
git push origin --all
git push origin --tags

# 5. 验证推送成功
git ls-remote origin
```

### **创建首次发布标签**

```bash
# 创建v1.0.0标签
git tag -a v1.0.0-phase1 -m "第一阶段MVP初始版本"

# 推送到远程
git push origin v1.0.0-phase1

# 查看所有标签
git tag -l
```

### **团队协作配置**

```bash
# 保护分支设置（在GitHub/GitLab网页端配置）
# 1. 保护main分支：禁止直接推送，需要PR
# 2. 保护develop分支：建议PR，允许团队推送
# 3. 设置CODEOWNERS（可选）

# 创建CODEOWNERS文件（可选）
cat > .github/CODEOWNERS << 'EOF'
# 核心模块负责人
/src/core/ @zhangsan
/src/data_processing/ @lisi
/src/forecasting/ @wangwu
/src/optimization/ @zhangsan

# 配置文件
/config/ @zhangsan

# 文档
/docs/ @lisi
README.md @zhangsan
EOF
```

---

## 📊 **Git仓库最终结构**

```bash
ireso-mvp/
├── .git/                    # Git仓库数据
├── .github/                 # GitHub配置
│   └── workflows/
│       └── simple-ci.yml   # CI配置
├── scripts/                 # 实用脚本
│   ├── git/                # Git工作流脚本
│   │   ├── simple-workflow.sh
│   │   └── simple-workflow.bat
│   ├── deploy.sh           # 部署脚本
│   └── deploy.bat
├── TEAM_GUIDE.md           # 团队使用指南
└── 原有项目文件结构...      # 你的所有项目文件
```

---

## 🔄 **日常开发示例**

### **场景1：张三开发新功能**

```bash
# 1. 开始新功能
./scripts/git/simple-workflow.sh start forecast-optimization

# 2. 编写代码...
# 修改 src/forecasting/forecast_engine.py
# 添加新功能

# 3. 提交更改
git add src/forecasting/forecast_engine.py
git commit -m "优化预测算法性能 [phase:1]"

# 4. 运行测试
python -m pytest tests/forecasting/ -v

# 5. 完成任务
./scripts/git/simple-workflow.sh finish
```

### **场景2：李四修复bug**

```bash
# 1. 开始修复
./scripts/git/simple-workflow.sh start fix-data-loading

# 2. 修复问题
# 修改 src/data_processing/loader.py

# 3. 提交修复
git add src/data_processing/loader.py
git commit -m "修复数据加载内存泄漏 [phase:1]"

# 4. 验证修复
./scripts/deploy.sh

# 5. 完成任务
./scripts/git/simple-workflow.sh finish
```

### **场景3：团队同步**

```bash
# 每天早上
./scripts/git/simple-workflow.sh update

# 查看状态
./scripts/git/simple-workflow.sh status

# 如果有合并冲突
git stash
git pull origin develop
git stash pop
# 手动解决冲突
git add .
git commit -m "解决合并冲突 [phase:1]"
```

---

## ⚡ **快速开始总结**

### **新成员加入（3分钟搞定）**

```bash
# 1. 克隆项目
git clone https://github.com/团队/ireso-mvp.git
cd ireso-mvp

# 2. 查看指南
cat TEAM_GUIDE.md

# 3. 开始第一个任务
./scripts/git/simple-workflow.sh start my-first-feature
```

### **项目经理发布版本**

```bash
# 1. 确保develop分支稳定
git checkout develop
./scripts/deploy.sh

# 2. 合并到main
git checkout main
git merge develop
git tag -a v1.0.1-phase1 -m "发布版本v1.0.1"

# 3. 推送到远程
git push origin main
git push origin v1.0.1-phase1
```

---

## 🎉 **方案特点总结**

### **极简设计**：

1. **2个主分支**：main + develop
2. **1个脚本**：完成80%日常操作
3. **最少规则**：只要记住[phase:1]标记
4. **快速上手**：新成员30分钟掌握

### **实用功能**：

1. **跨平台脚本**：支持Linux/Mac/Windows
2. **自动检查**：部署脚本确保质量
3. **团队协作**：清晰的工作流指南
4. **安全可靠**：基础保护机制

### **扩展性**：

1. **CI/CD就绪**：已配置基础流水线
2. **Docker支持**：已有配置文件
3. **文档完整**：团队指南+技术文档
4. **易于维护**：脚本化，可自动化

这个方案专门为2-3人小团队设计，**去除所有复杂流程，保留核心必要功能**，让团队能专注于开发而不是Git管理。
