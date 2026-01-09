# 🎓 **Git Bash团队培训材料（完整版）**

## 📚 **培训大纲**

### 模块1：环境准备 (30分钟)

- Git Bash安装与配置
- 项目初始化
- 开发环境检查

### 模块2：核心工作流 (45分钟)

- 日常开发流程
- 分支管理
- 代码提交规范

### 模块3：团队协作 (30分钟)

- 代码审查流程
- 冲突解决
- 最佳实践

### 模块4：实战演练 (45分钟)

- 完整功能开发演练
- 问题诊断与解决
- 工具技巧分享

---

## 📁 **培训材料文件结构**

```
培训材料/
├── 演示文稿/                    # PPT演示文稿
│   ├── 01-GitBash环境准备.pptx
│   ├── 02-核心工作流.pptx
│   ├── 03-团队协作.pptx
│   └── 04-实战演练.pptx
├── 操作手册/                    # 详细操作指南
│   ├── GitBash安装手册.pdf
│   ├── 日常开发操作手册.pdf
│   ├── 团队协作规范.pdf
│   └── 故障排除手册.pdf
├── 练习材料/                   # 练习用材料
│   ├── 练习任务清单.md
│   ├── 模拟冲突场景/
│   └── 代码审查示例/
├── 视频教程/                   # 录屏教程
│   ├── 01-环境安装.mp4
│   ├── 02-日常工作流.mp4
│   └── 03-团队协作.mp4
└── 考核材料/                   # 培训考核
    ├── 理论测试题.md
    ├── 实操考核题.md
    └── 考核评分表.md
```

---

## 🎯 **模块1：环境准备**

### **培训目标**：

- 成功安装配置Git Bash
- 克隆项目并完成初始化
- 理解项目结构

### **演示文稿内容** (`演示文稿/01-GitBash环境准备.pptx`)：

**Slide 1：标题页**

```
Git Bash环境准备
第一阶段MVP开发团队培训
[日期]
```

**Slide 2：为什么选择Git Bash？**

```
✅ 统一开发环境
✅ Linux命令兼容
✅ Git工具完整
✅ IDE无缝集成
✅ 减少"在我机器上可以"问题
```

**Slide 3：安装步骤**

```markdown
1. 下载Git for Windows
   https://git-scm.com/download/win

2. 安装关键选项：
   - ✅ Add Git Bash to Start Menu
   - ✅ Use VSCode as default editor
   - ✅ Add Git to PATH
   - ✅ Enable file system caching

3. 验证安装：
   git --version
   python --version
```

**Slide 4：项目初始化流程**

```bash
# 1. 打开Git Bash
# 2. 进入工作目录
cd /c/Users/你的用户名/projects

# 3. 克隆项目
git clone https://github.com/团队/lreso.git
cd lreso

# 4. 运行设置脚本
./scripts/git-setup.sh

# 5. 检查环境
./scripts/check-env.sh
```

**Slide 5：项目结构理解**

```
lreso/
├── src/                    # 源代码
│   ├── core/              # 核心模块
│   ├── data_processing/   # 数据处理
│   ├── forecasting/       # 预测模块
│   └── optimization/      # 优化模块
├── scripts/               # 实用脚本
├── tests/                 # 测试代码
├── config/                # 配置文件
└── docs/                  # 项目文档
```

**Slide 6：实用快捷命令**

```
lreso-start <任务>    # 开始新功能
lreso-finish         # 完成任务
lreso-update         # 更新代码
lreso-status         # 查看状态
lreso-deploy         # 部署测试
```

**Slide 7：练习任务**

```
🔹 任务1：安装Git Bash
🔹 任务2：克隆项目
🔹 任务3：运行初始化脚本
🔹 任务4：验证环境
🔹 任务5：查看项目结构
```

### **操作手册** (`操作手册/GitBash安装手册.pdf`)：

```markdown
# Git Bash安装与配置手册

## 一、软件下载

### 1.1 Git for Windows
- 下载地址：https://git-scm.com/download/win
- 选择64位版本
- 文件大小：约50MB

### 1.2 Python 3.10+
- 下载地址：https://www.python.org/downloads/
- 选择Windows installer (64-bit)
- 文件大小：约25MB

### 1.3 VSCode（推荐）
- 下载地址：https://code.visualstudio.com/
- 选择User Installer 64-bit
- 文件大小：约80MB

## 二、安装步骤

### 2.1 Git for Windows安装
```

安装程序：Git-2.xx.x-64-bit.exe

步骤：

1. 运行安装程序
2. 选择安装路径（默认即可）
3. 选择组件（全部默认）
4. 选择开始菜单文件夹（默认）
5. 选择默认编辑器：Use Visual Studio Code as Git's default editor
6. 调整PATH环境：Git from the command line and also from 3rd-party software
7. 选择SSH执行程序：Use bundled OpenSSH
8. 选择HTTPS传输后端：Use the OpenSSL library
9. 配置行结束符：Checkout Windows-style, commit Unix-style line endings
10. 配置终端模拟器：Use MinTTY
11. 选择默认行为：Default (fast-forward or merge)
12. 选择凭证助手：Git Credential Manager Core
13. 配置额外选项：
    - ✅ Enable file system caching
    - ✅ Enable symbolic links
14. 实验选项：不选
15. 点击Install

```

### 2.2 Python安装
```

安装程序：python-3.10.x-amd64.exe

步骤：

1. 运行安装程序
2. 勾选：✅ Add Python 3.10 to PATH
3. 选择Customize installation
4. 可选功能全部勾选
5. 高级选项：
   - ✅ Install for all users
   - ✅ Associate files with Python
   - ✅ Create shortcuts
   - ✅ Add Python to environment variables
   - ✅ Precompile standard library
   - ✅ Download debugging symbols
   - ✅ Download debug binaries
6. 选择安装路径（建议默认）
7. 点击Install
8. 禁用路径长度限制（Disable path length limit）

```

### 2.3 VSCode安装（可选）
```

安装程序：VSCodeUserSetup-x64-xxx.exe

步骤：

1. 运行安装程序
2. 接受协议
3. 选择安装路径
4. 选择开始菜单文件夹
5. 其他任务：
   - ✅ 创建桌面快捷方式
   - ✅ 将"通过Code打开"添加到右键菜单
   - ✅ 将Code注册为受支持的文件类型的编辑器
   - ✅ 添加到PATH
6. 点击Install

```

## 三、验证安装

### 3.1 打开Git Bash
- 方法1：开始菜单 → Git → Git Bash
- 方法2：桌面右键 → Git Bash Here
- 方法3：VSCode内置终端

### 3.2 验证命令
```bash
# 在Git Bash中执行
$ git --version
git version 2.xx.x.windows.1

$ python --version
Python 3.10.x

$ code --version
1.xx.x
```

### 3.3 配置Git用户

```bash
# 一次性配置
git config --global user.name "你的名字"
git config --global user.email "你的邮箱@example.com"

# 验证配置
git config --list | grep user
```

## 四、常见问题解决

### 问题1：Git Bash打开闪退

```
解决方案：
1. 以管理员身份运行
2. 检查防病毒软件
3. 重新安装Git for Windows
```

### 问题2：python命令找不到

```
解决方案：
1. 检查Python是否添加到PATH
2. 重启Git Bash
3. 使用python3命令
4. 重新安装Python并勾选Add to PATH
```

### 问题3：网络连接问题

```
解决方案：
1. 检查代理设置
2. 配置Git代理：
   git config --global http.proxy http://proxy.example.com:8080
3. 使用SSH代替HTTPS
```

## 五、优化配置

### 5.1 Git配置优化

```bash
# 防中文乱码
git config --global core.quotepath false
git config --global gui.encoding utf-8

# 换行符处理
git config --global core.autocrlf true

# 加速操作
git config --global core.fscache true
git config --global core.preloadindex true

# 保存凭证
git config --global credential.helper store
```

### 5.2 Git Bash美化

```bash
# 编辑 ~/.bashrc
cat >> ~/.bashrc << 'EOF'
# 颜色提示
export PS1='\[\033[01;32m\]\u@\h\[\033[00m\]:\[\033[01;34m\]\w\[\033[00m\]\$ '

# 别名
alias ll='ls -la'
alias la='ls -A'
alias l='ls -CF'

# 历史记录
export HISTSIZE=10000
export HISTFILESIZE=20000
export HISTCONTROL=ignoreboth

# 工作目录
cd /c/Users/你的用户名/projects
EOF

# 生效配置
source ~/.bashrc
```

### 5.3 VSCode集成

1. 打开VSCode
2. 安装扩展：
   - Python
   - GitLens
   - Git Graph
   - Remote - SSH
3. 设置终端：
   ```json
   {
     "terminal.integrated.defaultProfile.windows": "Git Bash",
     "git.path": "C:\\Program Files\\Git\\bin\\git.exe"
   }
   ```

## 六、环境检查清单

✅ Git安装成功
✅ Python安装成功
✅ VSCode安装成功（可选）
✅ Git用户配置完成
✅ 项目克隆成功
✅ 初始化脚本运行成功
✅ 环境检查通过
✅ 快捷命令可用

## 七、技术支持

遇到问题请联系：

- 团队技术负责人：[姓名]
- 问题反馈渠道：[Teams/Slack频道]
- 文档地址：[Confluence/Wiki链接]

---

*最后更新：[日期]*
*版本：v1.0*

```

---

## 🔄 **模块2：核心工作流**

### **演示文稿内容** (`演示文稿/02-核心工作流.pptx`)：

**Slide 1：标题页**
```

核心工作流培训
掌握日常开发流程

```

**Slide 2：开发流程全景图**
```

开始 → 开发 → 测试 → 提交 → 完成
   ↓        ↓        ↓       ↓
lreso-start 编码   lreso-deploy lreso-finish

```

**Slide 3：分支策略**
```

main      - 稳定版本，随时可发布
develop   - 开发集成，功能合并处
feature/* - 临时功能分支
hotfix/*  - 紧急修复分支

```

**Slide 4：开始新功能**
```bash
# 完整命令
./scripts/git-workflow.sh start feature-name

# 或使用快捷命令
lreso-start feature-name

# 发生了什么？
1. 切换到develop分支
2. 拉取最新代码
3. 创建feature/feature-name分支
4. 切换到新分支
```

**Slide 5：开发中的提交**

```bash
# 小步提交原则
git add .
git commit -m "做了什么 [phase:1]"

# 提交消息格式：
<简单描述> [phase:1]

# 示例：
修复预测模块内存泄漏 [phase:1]
添加XGBoost模型支持 [phase:1]
更新API文档 [phase:1]
```

**Slide 6：完成任务**

```bash
# 完整流程
lreso-finish

# 发生了什么？
1. 检查未提交更改
2. 切换到develop分支
3. 拉取最新代码
4. 合并功能分支
5. 推送到远程
6. 删除本地分支
```

**Slide 7：日常维护**

```bash
# 每天早上
lreso-update

# 查看状态
lreso-status

# 清理分支
./scripts/git-workflow.sh cleanup

# 部署测试
lreso-deploy
```

**Slide 8：练习任务**

```
🔹 任务1：创建功能分支
🔹 任务2：模拟提交代码
🔹 任务3：完成功能合并
🔹 任务4：解决模拟冲突
```

### **操作手册** (`操作手册/日常开发操作手册.pdf`)：

```markdown
# 日常开发操作手册

## 一、开始一天的工作

### 1.1 打开开发环境
```bash
# 步骤1：打开Git Bash
# 步骤2：进入项目目录
cd /c/Users/你的用户名/projects/lreso

# 步骤3：激活虚拟环境（如有）
source venv/Scripts/activate
```

### 1.2 更新代码库

```bash
# 运行更新命令
lreso-update

# 或完整命令
./scripts/git-workflow.sh update

# 检查更新结果
lreso-status
```

### 1.3 查看今日任务

```bash
# 查看团队任务板（如Jira、Trello）
# 或查看团队聊天记录

# 确定今日开发任务
# 示例：修复预测模块bug
```

## 二、开发新功能

### 2.1 开始功能开发

```bash
# 命令格式
lreso-start <任务名>

# 示例
lreso-start fix-forecast-bug

# 任务名规范：
# - 使用英文小写
# - 使用连字符连接
# - 描述简洁明确
# 好：fix-memory-leak
# 不好：fix_the_memory_leak_problem
```

### 2.2 开发过程

```bash
# 1. 编写代码（使用VSCode/PyCharm）
# 2. 频繁保存
# 3. 小步测试

# 运行相关测试
python -m pytest tests/test_forecasting.py -v

# 运行单个测试
python -m pytest tests/test_forecasting.py::TestForecastEngine -v

# 代码检查
python -m black --check src/forecasting/
python -m flake8 src/forecasting/
```

### 2.3 提交更改

```bash
# 查看更改状态
git status

# 查看具体更改
git diff

# 添加更改到暂存区
git add <文件>      # 添加特定文件
git add .          # 添加所有更改

# 提交更改
git commit -m "修复预测模块内存泄漏 [phase:1]"

# 提交消息要求：
# - 简明描述做了什么
# - 必须包含 [phase:1]
# - 建议关联任务编号
# 示例：修复预测模块内存泄漏 [phase:1] #TASK-123
```

### 2.4 处理多个提交

```bash
# 情况1：忘记添加文件
git add forgotten_file.py
git commit --amend -m "修复预测模块内存泄漏 [phase:1]"

# 情况2：修改上次提交
git add .
git commit --amend -m "修复预测模块内存泄漏并优化性能 [phase:1]"

# 情况3：拆分提交（复杂，建议寻求帮助）
```

## 三、完成任务

### 3.1 完成前检查

```bash
# 1. 运行所有相关测试
lreso-deploy

# 2. 检查代码格式
python -m black --check src/

# 3. 确保没有调试代码
grep -r "print(" src/ | grep -v "__pycache__"
grep -r "TODO" src/ | grep -v "__pycache__"
```

### 3.2 完成任务

```bash
# 运行完成命令
lreso-finish

# 交互过程：
# 1. 检查是否在功能分支
# 2. 询问是否提交未提交的更改
# 3. 自动合并到develop
# 4. 推送到远程仓库
# 5. 删除本地分支
```

### 3.3 验证完成

```bash
# 查看当前分支
git branch --show-current
# 应该显示：develop

# 查看最近提交
git log --oneline -3

# 查看远程状态
git remote show origin
```

## 四、日常维护操作

### 4.1 查看状态

```bash
# 查看详细状态
lreso-status

# 简略状态
git status

# 查看分支图
git log --oneline --graph --all -20
```

### 4.2 切换分支

```bash
# 切换到已有分支
git checkout develop
git checkout main

# 切换到远程分支（自动创建本地分支）
git checkout -b feature/new-feature origin/feature/new-feature

# 使用快捷命令
./scripts/git-workflow.sh switch develop
```

### 4.3 暂存工作

```bash
# 保存当前工作（未提交的更改）
git stash

# 查看暂存列表
git stash list

# 恢复最近暂存的工作
git stash pop

# 恢复指定暂存
git stash apply stash@{1}

# 删除暂存
git stash drop stash@{0}
```

### 4.4 清理分支

```bash
# 查看可清理的分支
git branch --merged develop | grep -v "develop" | grep -v "main"

# 安全清理
./scripts/git-workflow.sh cleanup

# 强制删除分支（慎用）
git branch -D <分支名>
```

## 五、代码回退

### 5.1 撤销未提交的更改

```bash
# 撤销工作区的更改（危险！）
git checkout -- <文件>

# 撤销所有未提交更改
git checkout -- .

# 撤销暂存区的更改
git reset HEAD <文件>
```

### 5.2 撤销提交

```bash
# 撤销最近一次提交（保留更改）
git reset --soft HEAD~1

# 撤销最近一次提交（丢弃更改）
git reset --hard HEAD~1

# 撤销到指定提交
git reset --hard <commit-hash>
```

### 5.3 恢复被删除的内容

```bash
# 查看提交历史
git log --oneline

# 恢复指定提交
git checkout <commit-hash> -- <文件>

# 恢复整个提交
git revert <commit-hash>
```

## 六、最佳实践

### 6.1 提交频率

```
✅ 每完成一个小功能就提交
✅ 修复一个bug就提交
✅ 添加一组测试就提交
✅ 更新文档就提交

❌ 一天只提交一次
❌ 多个不相关的更改一起提交
❌ 提交无法运行的代码
```

### 6.2 提交消息

```
✅ 简短描述 + [phase:1]
✅ 关联任务编号
✅ 说明做了什么

❌ 无意义的消息如"update"
❌ 过长的描述
❌ 忘记阶段标记
```

### 6.3 分支管理

```
✅ 一个功能一个分支
✅ 及时删除已合并分支
✅ 保持分支简短生存周期

❌ 长期不合并的分支
❌ 在主分支直接开发
❌ 分支命名随意
```

## 七、常用命令速查

### 7.1 基础命令

```bash
# 状态查看
git status
git log --oneline -10
git diff

# 分支操作
git branch -a
git checkout <分支>
git branch -d <分支>

# 远程操作
git fetch
git pull
git push
```

### 7.2 项目专用命令

```bash
# 工作流命令
lreso-start <任务>    # 开始新功能
lreso-finish         # 完成任务
lreso-update         # 更新代码
lreso-status         # 查看状态

# 部署命令
lreso-deploy         # 部署测试
./scripts/check-env.sh  # 环境检查
```

### 7.3 调试命令

```bash
# 查看配置
git config --list

# 查看文件历史
git log --oneline -- <文件>

# 查看谁最后修改
git blame <文件>
```

## 八、遇到问题怎么办？

### 第一步：自查

1. 运行 `./scripts/check-env.sh`
2. 查看 `docs/gitbash-guide.md`
3. 搜索错误信息

### 第二步：团队求助

1. 在团队群中描述问题
2. 提供错误截图
3. 说明操作步骤

### 第三步：应急措施

```bash
# 保存当前工作
git stash

# 恢复干净状态
git checkout develop
git fetch origin
git reset --hard origin/develop

# 恢复工作
git stash pop
```

---

*附录：常用Git命令海报（见附件）*

```

---

## 👥 **模块3：团队协作**

### **演示文稿内容** (`演示文稿/03-团队协作.pptx`)：

**Slide 1：标题页**
```

团队协作规范
高效协同，代码一致

```

**Slide 2：协作原则**
```

✅ 沟通优先
✅ 代码审查
✅ 及时同步
✅ 互相备份

```

**Slide 3：代码审查流程**
```

开发者提交PR → 审查者审查 → 讨论修改 → 合并通过
      ↓             ↓           ↓          ↓
  创建分支     检查代码质量   沟通改进   合并到develop

```

**Slide 4：冲突预防**
```bash
# 预防措施
1. 频繁同步
   lreso-update

2. 小步提交
   git add .
   git commit -m "小步骤 [phase:1]"

3. 及时沟通
   告知团队成员你在修改哪些文件
```

**Slide 5：冲突解决**

```bash
# 遇到冲突时
1. 保存当前工作
   git stash

2. 获取最新代码
   git checkout develop
   git pull origin develop

3. 恢复工作并解决
   git checkout 你的分支
   git stash pop
   # 手动解决冲突
   git add .
   git rebase --continue
```

**Slide 6：代码审查清单**

```
🔍 功能正确性
🔍 代码可读性
🔍 测试完整性
🔍 性能影响
🔍 安全考虑
```

**Slide 7：沟通工具**

```
💬 即时沟通：Teams/Slack
📝 任务管理：Jira/Trello
🔧 代码审查：GitHub/GitLab
📚 文档共享：Confluence/Wiki
```

**Slide 8：练习任务**

```
🔹 任务1：模拟代码审查
🔹 任务2：解决合并冲突
🔹 任务3：团队协作演练
```

### **操作手册** (`操作手册/团队协作规范.pdf`)：

```markdown
# 团队协作规范

## 一、团队协作原则

### 1.1 沟通优先原则
```

✅ 开始修改重要文件前，在团队群中通知
✅ 遇到问题30分钟内无法解决，立即求助
✅ 每天站会同步进度和问题
✅ 代码审查时充分沟通，不猜测意图

```

### 1.2 代码一致性原则
```

✅ 遵循代码规范（Black、Flake8）
✅ 使用统一的提交消息格式
✅ 保持目录结构一致
✅ 使用团队约定的命名规范

```

### 1.3 备份与恢复原则
```

✅ 重要修改前先提交或暂存
✅ 每天下班前推送代码到远程
✅ 关键功能完成后立即合并
✅ 保持develop分支始终可运行

```

## 二、代码审查规范

### 2.1 审查流程
```mermaid
graph TD
    A[开发者完成功能] --> B[创建Pull Request]
    B --> C[指派审查者]
    C --> D{审查通过?}
    D -->|是| E[合并到develop]
    D -->|否| F[讨论修改]
    F --> B
```

### 2.2 审查时间要求

| PR规模         | 首次响应时间 | 完成审查时间 |
| -------------- | ------------ | ------------ |
| 小 (<200行)    | 2小时内      | 4小时内      |
| 中 (200-500行) | 4小时内      | 24小时内     |
| 大 (>500行)    | 提前沟通     | 48小时内     |

### 2.3 审查要点清单

```markdown
## 代码审查清单

### 功能正确性
- [ ] 功能是否符合需求描述？
- [ ] 边界条件处理是否完善？
- [ ] 是否有明显的逻辑错误？
- [ ] 性能是否可接受？

### 代码质量
- [ ] 代码是否可读性强？
- [ ] 函数长度是否适中（<50行）？
- [ ] 注释是否充分但不冗余？
- [ ] 是否遵循PEP 8规范？
- [ ] 是否有重复代码？

### 测试覆盖
- [ ] 是否有单元测试？
- [ ] 测试用例是否充分？
- [ ] 边界条件是否有测试？
- [ ] 测试代码质量如何？

### 安全与维护
- [ ] 是否有硬编码密码/密钥？
- [ ] 输入验证是否充分？
- [ ] 错误处理是否完善？
- [ ] 日志记录是否恰当？
```

### 2.4 审查评论规范

```markdown
**文件**: `src/module/file.py`
**位置**: 第42行
**问题**: 硬编码了API地址，不便于环境切换
**建议**: 将地址提取到配置文件中
**优先级**: 中

**示例评论**:
```

@开发者 在 `src/api/client.py:56` 发现硬编码的URL：
`BASE_URL = "http://production.api.com"`

建议修改为从配置读取：
`BASE_URL = config.get("api", "base_url")`

这样可以在不同环境（开发/测试/生产）中使用不同的配置。

```

```

### 2.5 PR描述模板

```markdown
## 变更描述
<!-- 简要描述本次PR的变更内容 -->

## 关联任务
<!-- 关联的任务编号，如：关联 #TASK-123 -->

## 变更类型
- [ ] 新功能
- [ ] Bug修复  
- [ ] 文档更新
- [ ] 代码重构
- [ ] 性能优化
- [ ] 测试相关

## 测试覆盖
- [ ] 单元测试已添加/更新
- [ ] 集成测试通过
- [ ] 手动测试完成

## 自查清单
- [ ] 代码符合Black规范
- [ ] 通过Flake8检查
- [ ] 文档已更新
- [ ] 无新增警告
- [ ] 已通过lreso-deploy检查
```

## 三、冲突解决指南

### 3.1 冲突预防

```bash
# 1. 频繁同步
./scripts/git-workflow.sh update

# 2. 小范围修改
#    避免同时修改同一个文件的相邻部分

# 3. 及时沟通
#    在团队群中说明："我正在修改src/forecasting/base_predictor.py"
```

### 3.2 冲突解决步骤

```bash
# 步骤1：保存当前工作
git stash

# 步骤2：更新到最新
git checkout develop
git pull origin develop

# 步骤3：恢复工作
git checkout your-feature-branch
git stash pop

# 步骤4：尝试合并
git merge develop

# 步骤5：解决冲突（如果出现）
#    冲突文件会包含：
#    <<<<<<< HEAD
#    你的代码
#    =======
#    其他人的代码
#    >>>>>>> develop
#
#    手动编辑文件，保留需要的部分

# 步骤6：标记解决
git add resolved-file.py
git commit -m "解决合并冲突 [phase:1]"
```

### 3.3 使用rebase解决冲突

```bash
# 更优雅的解决方式（推荐）
git checkout your-feature-branch
git rebase develop

# 遇到冲突时：
# 1. 解决冲突
# 2. git add <文件>
# 3. git rebase --continue

# 或放弃rebase：
git rebase --abort
```

### 3.4 复杂冲突处理

```yaml
场景: 多人修改同一复杂模块
解决方案:
  1. 召开临时会议
  2. 确定最终方案
  3. 指定一人负责合并
  4. 其他人暂停相关修改
  5. 合并完成后通知团队
```

## 四、团队沟通规范

### 4.1 日常沟通

```
上午站会（9:30-9:45）:
- 昨天完成了什么
- 今天计划做什么  
- 遇到什么问题

下午同步（16:00-16:10）:
- 进度更新
- 需要帮助的地方
- 明日计划
```

### 4.2 问题求助格式

```
[问题求助] <模块> - <简要描述>

详细描述：
1. 我做了什么操作
2. 期望得到什么结果
3. 实际得到了什么
4. 错误信息（截图）
5. 我已尝试的解决方式

示例：
[问题求助] Git - 合并冲突无法解决

详细描述：
1. 运行了 git rebase develop
2. 期望：正常合并代码
3. 实际：出现冲突，无法继续
4. 错误信息：CONFLICT (content): Merge conflict in src/forecasting.py
5. 已尝试：手动编辑文件，但仍有问题
```

### 4.3 代码审查沟通

```
评论格式：
@对方 具体问题 + 具体建议

正面反馈：
@小明 这个重构很好，让代码更清晰了！特别是提取了重复逻辑到utils.py

改进建议：
@小明 这里可能有个边界条件没考虑到，当input_data为空时会不会出错？

提问：
@小明 这个函数为什么要用递归？会不会有栈溢出的风险？
```

## 五、备份与恢复

### 5.1 日常备份

```bash
# 每天下班前
git add .
git commit -m "下班前备份 [phase:1]"
git push origin 当前分支

# 或使用暂存
git stash
git stash push -m "下班备份 $(date +%Y%m%d)"
```

### 5.2 代码恢复

```bash
# 恢复误删的文件
git checkout HEAD -- 误删的文件.py

# 恢复到某个时间点
git log --oneline --since="2 days ago"
git checkout <commit-hash> -- 文件.py

# 恢复整个分支
git reflog
git reset --hard HEAD@{1}
```

### 5.3 数据备份

```
重要数据文件：
- config/ 下的配置文件
- data/sample/ 下的示例数据
- docs/ 下的文档

备份方式：
1. 提交到Git（小型文件）
2. 使用团队共享网盘（大型文件）
3. 定期打包归档
```

## 六、紧急情况处理

### 6.1 生产环境紧急修复

```bash
# 步骤1：从main创建热修复分支
git checkout main
git checkout -b hotfix/紧急问题描述

# 步骤2：快速修复并测试
# 步骤3：合并到main和develop
git checkout main
git merge --no-ff hotfix/紧急问题描述
git tag -a v1.0.x-phase1-hotfix -m "紧急修复"

git checkout develop
git merge main

# 步骤4：通知团队
```

### 6.2 代码库损坏恢复

```bash
# 方案1：从远程恢复
rm -rf .git
git init
git remote add origin <仓库地址>
git fetch origin
git checkout -b develop origin/develop

# 方案2：克隆新副本
cd ..
mv lreso lreso-backup-$(date +%Y%m%d)
git clone <仓库地址> lreso
```

### 6.3 人员交接流程

```
1. 文档更新
   - 更新所有相关文档
   - 添加交接说明

2. 代码审查
   - 确保代码有充分注释
   - 进行知识传递会议

3. 权限转移
   - 转移相关系统权限
   - 更新联系人信息
```

## 七、质量保证

### 7.1 代码质量门禁

```bash
# 提交前必须通过
./scripts/git-workflow.sh finish  # 自动运行检查

# 手动检查
python -m black --check src/
python -m flake8 src/
python -m pytest tests/ -v
```

### 7.2 定期代码审查

```
每周五下午：代码审查会
- 随机抽查本周提交
- 分享优秀代码
- 讨论改进点
- 更新编码规范
```

### 7.3 持续改进

```
每月回顾：
1. 收集团队反馈
2. 分析常见问题
3. 更新工作流程
4. 优化工具脚本
```

## 八、附录

### 8.1 团队联系人

| 角色       | 姓名 | 联系方式         | 职责               |
| ---------- | ---- | ---------------- | ------------------ |
| 技术负责人 | 张三 | teams: @zhangsan | 技术决策、代码审查 |
| 开发人员   | 李四 | teams: @lisi     | 功能开发、测试     |
| 开发人员   | 王五 | teams: @wangwu   | 功能开发、文档     |

### 8.2 重要链接

- 代码仓库：https://github.com/团队/lreso
- 文档站点：https://confluence.example.com/lreso
- 任务看板：https://jira.example.com/projects/LRESO
- 团队频道：teams://teams.microsoft.com/l/channel/...

### 8.3 紧急联系方式

- 技术问题：技术负责人
- 流程问题：项目经理
- 系统问题：IT支持
- 下班时间紧急：团队值班表

```

---

## 🏋️ **模块4：实战演练**

### **练习材料** (`练习材料/练习任务清单.md`)：

```markdown
# 实战演练任务清单

## 练习1：环境准备与初始化

### 任务1.1：安装Git Bash
```

目标：成功安装并验证Git Bash
步骤：

1. 下载Git for Windows安装包
2. 按照安装手册完成安装
3. 验证安装：
   - 打开Git Bash
   - 运行 git --version
   - 运行 python --version

```

### 任务1.2：项目克隆与初始化
```

目标：克隆项目并完成环境配置
步骤：

1. 在Git Bash中进入工作目录
2. 克隆项目：git clone <仓库地址>
3. 进入项目目录：cd lreso
4. 运行初始化脚本：./scripts/git-setup.sh
5. 验证环境：./scripts/check-env.sh
6. 添加快捷命令到bashrc

```

## 练习2：基础工作流演练

### 任务2.1：创建第一个功能
```

目标：掌握功能开发完整流程
场景：为预测模块添加一个简单的工具函数

步骤：

1. 开始新功能：lreso-start add-forecast-utils
2. 创建文件：src/forecasting/utils.py
3. 编写一个简单的工具函数：
   ```python
   def calculate_mape(actual, predicted):
       """计算MAPE（平均绝对百分比误差）"""
       import numpy as np
       actual, predicted = np.array(actual), np.array(predicted)
       return np.mean(np.abs((actual - predicted) / actual)) * 100
   ```
4. 添加测试：tests/test_forecasting_utils.py
5. 提交更改：git add . && git commit -m "添加MAPE计算工具 [phase:1]"
6. 完成任务：lreso-finish

```

### 任务2.2：多步提交练习
```

目标：练习小步提交
场景：分步完善工具函数

步骤：

1. 开始新功能：lreso-start enhance-forecast-utils
2. 步骤1：添加输入验证

   ```python
   def validate_inputs(actual, predicted):
       if len(actual) != len(predicted):
           raise ValueError("实际值和预测值长度不一致")
       return True
   ```

   git add . && git commit -m "添加输入验证 [phase:1]"
3. 步骤2：添加异常处理

   ```python
   def safe_calculate_mape(actual, predicted):
       try:
           validate_inputs(actual, predicted)
           return calculate_mape(actual, predicted)
       except Exception as e:
           print(f"计算MAPE时出错: {e}")
           return None
   ```

   git add . && git commit -m "添加安全计算函数 [phase:1]"
4. 步骤3：添加文档

   ```python
   # 添加函数文档字符串
   ```

   git add . && git commit -m "完善函数文档 [phase:1]"
5. 完成任务：lreso-finish

```

## 练习3：团队协作演练

### 任务3.1：模拟代码审查
```

目标：练习代码审查流程
分组：2人一组，轮流扮演开发者和审查者

场景：开发一个数据验证模块

开发者任务：

1. 创建分支：lreso-start data-validation
2. 实现数据验证类：
   ```python
   class DataValidator:
       def validate_numeric(self, data):
           # 验证数据是否为数值型
           pass

       def validate_range(self, data, min_val, max_val):
           # 验证数据在指定范围内
           pass
   ```
3. 提交PR（模拟）

审查者任务：

1. 审查代码，提出问题
2. 使用审查清单
3. 给出具体建议
4. 讨论改进方案

共同任务：

1. 根据反馈修改代码
2. 完成合并流程

```

### 任务3.2：解决合并冲突
```

目标：掌握冲突解决方法
分组：2人一组

步骤：

1. 两人同时从develop创建分支：
   成员A：lreso-start conflict-exercise-a
   成员B：lreso-start conflict-exercise-b
2. 两人同时修改同一个文件：
   文件：src/core/utils.py
   修改同一个函数的不同部分
3. 成员A先合并：
   lreso-finish
4. 成员B尝试合并，会遇到冲突
5. 成员B解决冲突：
   git stash
   git checkout develop
   git pull origin develop
   git checkout conflict-exercise-b
   git stash pop

   # 手动解决冲突

   git add .
   git commit -m "解决合并冲突 [phase:1]"
   lreso-finish

```

### 任务3.3：紧急修复演练
```

目标：掌握热修复流程
场景：发现预测模块有严重bug需要立即修复

步骤：

1. 切换到main分支：git checkout main
2. 创建热修复分支：git checkout -b hotfix/forecast-critical-bug
3. 模拟修复bug
4. 测试修复：./scripts/deploy.sh
5. 合并到main：
   git checkout main
   git merge --no-ff hotfix/forecast-critical-bug
   git tag -a v1.0.1-phase1 -m "紧急修复预测bug"
6. 合并到develop：
   git checkout develop
   git merge main
7. 删除热修复分支：git branch -d hotfix/forecast-critical-bug

```

## 练习4：高级功能演练

### 任务4.1：复杂功能开发
```

目标：综合运用所学知识
场景：实现一个完整的预测流程

要求：

1. 使用完整的工作流
2. 包含多个提交
3. 编写充分的测试
4. 包含文档
5. 进行代码审查

具体任务：
开发一个简单的预测流水线：

1. 数据加载 → 2. 特征工程 → 3. 模型训练 → 4. 预测 → 5. 评估

时间：2小时

```

### 任务4.2：性能优化演练
```

目标：学习性能分析和优化
场景：优化现有代码性能

步骤：

1. 使用cProfile分析性能：
   ```bash
   python -m cProfile -o profile.stats src/forecasting/forecast_engine.py
   ```
2. 使用snakeviz可视化：
   ```bash
   pip install snakeviz
   snakeviz profile.stats
   ```
3. 找到性能瓶颈
4. 进行优化
5. 验证优化效果

```

### 任务4.3：部署流程演练
```

目标：掌握完整部署流程
步骤：

1. 本地测试：lreso-deploy
2. Docker构建（如果配置了）：
   ```bash
   docker build -t lreso-phase1:test .
   docker run --rm lreso-phase1:test python -m pytest tests/test_smoke.py
   ```
3. 模拟生产部署：
   ```bash
   # 备份当前环境
   cp .env .env.backup

   # 切换生产配置
   cp config/production.yaml config/base.yaml

   # 运行生产环境测试
   python main.py --mode=production --test

   # 恢复配置
   mv .env.backup .env
   cp config/development.yaml config/base.yaml
   ```

```

## 练习5：故障排除演练

### 任务5.1：常见错误解决
```

目标：学习诊断和解决问题

模拟场景：

1. Git提交失败
2. Python导入错误
3. 测试运行失败
4. 依赖安装问题
5. 权限问题

任务：教练故意制造错误，学员诊断并解决

```

### 任务5.2：环境恢复演练
```

目标：掌握环境恢复技能

步骤：

1. 教练故意破坏环境：

   - 删除关键文件
   - 修改配置文件
   - 破坏Git仓库
2. 学员恢复环境：

   - 使用Git恢复文件
   - 从备份恢复配置
   - 重新初始化环境

```

### 任务5.3：协作故障演练
```

目标：练习团队协作解决问题

场景：线上系统出现问题

流程：

1. 发现问题（教练模拟）
2. 紧急会议讨论
3. 分工合作
4. 快速修复
5. 验证修复
6. 事后总结

```

## 考核标准

### 完成标准：
- ✅ 所有基础任务完成
- ✅ 代码审查合格
- ✅ 冲突解决成功
- ✅ 部署测试通过
- ✅ 团队协作顺畅

### 评分维度：
| 维度 | 权重 | 说明 |
|------|------|------|
| 技术能力 | 40% | 代码质量、问题解决 |
| 流程掌握 | 30% | 工作流使用、工具掌握 |
| 团队协作 | 20% | 沟通、协作、审查 |
| 学习能力 | 10% | 问题诊断、学习速度 |

### 考核结果：
- 优秀（90-100分）：熟练掌握所有技能
- 良好（75-89分）：掌握核心技能，需少量指导
- 合格（60-74分）：基本掌握，需较多指导
- 需改进（<60分）：需要重新培训

## 资源支持

### 参考资料：
1. `docs/gitbash-guide.md` - Git Bash使用指南
2. `操作手册/` - 详细操作手册
3. 培训视频 - 录屏教程

### 支持人员：
- 主教练：[姓名] - 负责整体培训
- 助教：[姓名] - 协助练习指导
- 技术支持：[姓名] - 环境问题支持

### 练习环境：
- 独立练习仓库：https://github.com/团队/lreso-training
- 模拟环境：已准备好的Docker环境
- 备份系统：随时可以恢复练习环境

## 时间安排

| 时间段 | 内容 | 时长 | 负责人 |
|--------|------|------|--------|
| 09:00-09:30 | 环境准备 | 30min | 全体 |
| 09:30-10:30 | 基础工作流 | 60min | 教练 |
| 10:30-11:00 | 练习1-2 | 30min | 学员 |
| 11:00-11:45 | 团队协作 | 45min | 教练 |
| 11:45-12:30 | 练习3 | 45min | 学员 |
| 13:30-14:15 | 高级功能 | 45min | 教练 |
| 14:15-15:00 | 练习4 | 45min | 学员 |
| 15:00-15:30 | 故障排除 | 30min | 教练 |
| 15:30-16:30 | 综合演练 | 60min | 学员 |
| 16:30-17:00 | 考核与反馈 | 30min | 全体 |

---

**培训目标**：通过一天培训，使团队成员能够：
1. 独立完成日常开发工作
2. 有效进行团队协作
3. 解决常见开发问题
4. 遵循团队规范流程
```

---

## 📊 **考核材料**

### **理论测试题** (`考核材料/理论测试题.md`)：

```markdown
# Git Bash团队培训理论测试

## 一、选择题（每题5分，共30分）

### 1. 开始新功能的正确命令是：
A) `git start feature-name`
B) `lreso-start feature-name` 
C) `./start.sh feature-name`
D) `git checkout -b feature/feature-name`

### 2. 提交消息的正确格式是：
A) `更新了代码`
B) `fix bug`
C) `修复内存泄漏问题 [phase:1]`
D) `fixed memory leak issue for phase1`

### 3. 每天早上开始工作应该首先：
A) 直接开始写代码
B) 查看社交媒体
C) 运行 `lreso-update`
D) 重启电脑

### 4. 遇到合并冲突时，第一步应该：
A) 删除冲突文件重新写
B) 找同事帮忙解决
C) 使用 `git stash` 保存当前工作
D) 放弃自己的修改

### 5. 代码审查时最重要的原则是：
A) 尽快完成审查
B) 只关注语法错误
C) 充分沟通，理解意图
D) 指出所有问题但不给建议

### 6. 紧急修复生产环境bug的正确流程是：
A) 直接在main分支修改
B) 创建hotfix分支，修复后合并到main和develop
C) 在develop分支修复然后合并到main
D) 等下次版本发布时修复

## 二、判断题（每题5分，共20分）

### 7. 一个功能分支应该长期存在，方便后续修改。（对/错）

### 8. 提交代码前必须运行 `lreso-deploy` 确保测试通过。（对/错）

### 9. Git Bash中可以使用大部分Linux命令。（对/错）

### 10. 代码审查时应该尽可能找出所有小问题，无论是否重要。（对/错）

## 三、简答题（每题10分，共30分）

### 11. 描述从开始新功能到完成功能的完整流程（至少5个步骤）。

### 12. 列出代码审查时需要检查的3个主要方面，并各举一个例子。

### 13. 遇到"Permission denied"错误时，可能的解决方案有哪些？

## 四、场景分析题（20分）

### 14. 场景描述：
你正在开发一个新功能，突然发现有一个紧急bug需要修复。你当前的功能已经完成了一半，有未提交的更改。同时，团队其他成员也在develop分支上提交了新代码。

请描述：
1. 你会如何处理当前未完成的工作？
2. 如何切换到紧急bug修复？
3. 修复完成后如何回到原来的功能开发？
4. 如何避免在这个过程中产生冲突？

---

## 参考答案

### 选择题：
1. B) `lreso-start feature-name`
2. C) `修复内存泄漏问题 [phase:1]`
3. C) 运行 `lreso-update`
4. C) 使用 `git stash` 保存当前工作
5. C) 充分沟通，理解意图
6. B) 创建hotfix分支，修复后合并到main和develop

### 判断题：
7. 错 - 功能分支应该及时合并和删除
8. 对 - 提交前应该确保测试通过
9. 对 - Git Bash兼容大部分Linux命令
10. 错 - 应该关注重要问题，避免过度审查

### 简答题：
11. 完整流程：
   1) `lreso-start feature-name`
   2) 编写代码，小步提交
   3) 运行测试：`lreso-deploy`
   4) `lreso-finish` 完成任务
   5) 验证合并结果

12. 代码审查方面：
   - 功能正确性：检查逻辑是否正确，边界条件处理
   - 代码质量：可读性、规范遵循、重复代码
   - 测试覆盖：是否有充分测试，测试质量
   
   示例：检查输入验证是否完善，函数是否太长，是否有单元测试

13. "Permission denied"解决方案：
   - 检查文件权限：`ls -la`
   - 使用管理员权限运行
   - 检查文件是否被其他进程占用
   - 给脚本添加执行权限：`chmod +x script.sh`

### 场景分析题：
14. 处理步骤：
   1) 保存当前工作：`git stash`
   2) 切换到main分支创建热修复：`git checkout main && git checkout -b hotfix/bug-description`
   3) 修复bug，测试，合并到main和develop
   4) 回到原功能分支：`git checkout feature/your-feature`
   5) 恢复工作：`git stash pop`
   6) 更新代码：`git rebase develop`（解决可能的冲突）
   7) 继续开发

   避免冲突：频繁更新、小步提交、及时沟通
```

### **实操考核题** (`考核材料/实操考核题.md`)：

```markdown
# Git Bash团队培训实操考核

## 考核说明
- 时间：60分钟
- 环境：已配置好的开发环境
- 要求：独立完成所有任务
- 评分：按完成时间和质量评分

## 考核任务

### 任务1：环境检查（10分）
```bash
# 要求：运行环境检查脚本，确保所有检查通过
./scripts/check-env.sh
```

**评分标准**：

- 所有检查通过：10分
- 1-2个警告：8分
- 3-5个警告：6分
- 有错误未解决：0分

### 任务2：功能开发流程（30分）

```bash
# 要求：完成一个完整的功能开发流程
# 功能：在src/utils/下创建math_utils.py，包含以下函数：
# 1. calculate_mean(numbers) - 计算平均值
# 2. calculate_std(numbers) - 计算标准差
# 3. 编写相应的单元测试
```

**步骤**：

1. 开始新功能：`lreso-start add-math-utils`
2. 创建目录和文件
3. 实现函数
4. 编写测试
5. 提交更改（至少2次提交）
6. 运行测试确保通过
7. 完成任务

**评分标准**：

- 完成所有步骤：30分
- 缺少测试：-10分
- 提交少于2次：-5分
- 代码不符合规范：-5分
- 未包含阶段标记：-5分

### 任务3：冲突解决（20分）

```bash
# 要求：解决模拟的合并冲突
# 已准备好的冲突场景：
# 1. 文件：src/core/conflict_exercise.py
# 2. 模拟两人同时修改同一文件
```

**步骤**：

1. 切换到冲突分支：`git checkout conflict-exercise`
2. 尝试合并develop：`git merge develop`
3. 解决出现的冲突
4. 完成合并
5. 验证结果

**评分标准**：

- 成功解决冲突：20分
- 部分解决：10分
- 放弃或失败：0分
- 解决但有遗留问题：-5分

### 任务4：代码审查（20分）

```bash
# 要求：对提供的代码进行审查
# 文件：review_example.py（已准备有问题的代码）
```

**任务**：

1. 阅读提供的代码
2. 使用代码审查清单
3. 找出至少3个问题
4. 给出具体的改进建议
5. 填写审查意见表

**评分标准**：

- 找到3个以上问题：20分
- 找到2个问题：15分
- 找到1个问题：10分
- 审查意见具体有用：+5分
- 使用审查清单：+5分

### 任务5：紧急修复（20分）

```bash
# 要求：模拟生产环境紧急修复
# 场景：发现utils模块有除零错误风险
```

**步骤**：

1. 从main创建热修复分支
2. 修复除零错误
3. 添加测试验证修复
4. 合并到main和develop
5. 打标签

**评分标准**：

- 流程正确：20分
- 修复有效：+5分
- 有测试验证：+5分
- 标签规范：+5分
- 忘记合并到develop：-10分

## 时间要求

| 任务  | 建议时间 | 最长时间 |
| ----- | -------- | -------- |
| 任务1 | 5分钟    | 10分钟   |
| 任务2 | 20分钟   | 30分钟   |
| 任务3 | 10分钟   | 15分钟   |
| 任务4 | 10分钟   | 15分钟   |
| 任务5 | 15分钟   | 20分钟   |
| 总计  | 60分钟   | 90分钟   |

## 评分等级

- 优秀：90-100分（熟练掌握所有技能）
- 良好：75-89分（掌握核心技能，需少量指导）
- 合格：60-74分（基本掌握，需较多指导）
- 需改进：<60分（需要重新培训）

## 考核环境

- Git Bash已安装配置
- Python环境正常
- 项目已克隆
- 网络连接正常
- 提供完整的参考文档

## 注意事项

1. 遇到问题可查阅文档，但不允许求助他人
2. 所有操作必须在Git Bash中完成
3. 考核过程会被记录（用于反馈和改进）
4. 完成后请保存所有输出结果

## 提交要求

考核完成后，请：

1. 保存Git日志：`git log --oneline --all -20 > exam-result.log`
2. 保存测试结果：`pytest --tb=short > test-result.log`
3. 填写自我评估表
4. 将所有文件打包提交

---

**祝你好运！**

```

---

## 🎥 **视频教程脚本**

### **视频1：环境安装** (`视频教程/01-环境安装.md`)：

```markdown
# 视频教程脚本：Git Bash环境安装

## 视频信息
- 标题：Git Bash环境安装与配置
- 时长：15分钟
- 目标观众：Windows开发新手
- 录制工具：OBS Studio + PowerPoint

## 分镜脚本

### 开头（0:00-1:00）
```

[画面]：培训标题页 + 背景音乐
[配音]：欢迎参加Git Bash团队培训。本视频将指导你完成开发环境的安装和配置。
[字幕]：Git Bash环境安装指南

```

### 第一部分：软件下载（1:00-3:00）
```

[画面]：浏览器操作演示
[配音]：首先，我们需要下载三个必要的软件：Git for Windows、Python和VSCode。
[操作]：

1. 打开浏览器，访问 git-scm.com/download/win
2. 点击下载64位版本
3. 访问 python.org/downloads
4. 下载Python 3.10+ Windows安装程序
5. 访问 code.visualstudio.com
6. 下载VSCode
   [字幕]：下载必要的开发软件

```

### 第二部分：安装Git for Windows（3:00-6:00）
```

[画面]：安装程序屏幕录制
[配音]：现在开始安装Git for Windows。注意以下关键选项：
[操作]：

1. 运行Git安装程序
2. 选择安装路径（默认）
3. 选择组件（全部默认）
4. 选择开始菜单文件夹（默认）
5. 关键选择：使用VSCode作为默认编辑器
6. 关键选择：Git from command line and also from 3rd-party software
7. 关键选择：Use bundled OpenSSH
8. 关键选择：Use the OpenSSL library
9. 关键选择：Checkout Windows-style, commit Unix-style line endings
10. 关键选择：Use MinTTY
11. 关键选择：Default (fast-forward or merge)
12. 关键选择：Git Credential Manager Core
13. 重要选项：Enable file system caching 和 Enable symbolic links
14. 点击Install
    [字幕]：安装Git for Windows的关键选项

```

### 第三部分：安装Python（6:00-8:00）
```

[画面]：Python安装程序屏幕录制
[配音]：接下来安装Python。最重要的是将Python添加到PATH。
[操作]：

1. 运行Python安装程序
2. 勾选：Add Python 3.10 to PATH
3. 选择Customize installation
4. 可选功能全部勾选
5. 高级选项：Install for all users, Add Python to environment variables
6. 选择安装路径（默认）
7. 点击Install
8. 安装完成后点击"Disable path length limit"
   [字幕]：安装Python并添加到PATH

```

### 第四部分：安装VSCode（8:00-9:00）
```

[画面]：VSCode安装程序
[配音]：VSCode是可选的，但强烈推荐安装。
[操作]：

1. 运行VSCode安装程序
2. 接受协议
3. 选择安装路径
4. 勾选所有任务选项：
   - 创建桌面快捷方式
   - 添加到右键菜单
   - 添加到PATH
5. 点击Install
   [字幕]：安装VSCode并配置集成

```

### 第五部分：验证安装（9:00-11:00）
```

[画面]：Git Bash终端操作
[配音]：安装完成后，我们来验证一切是否正常工作。
[操作]：

1. 打开Git Bash（开始菜单 → Git → Git Bash）
2. 验证Git：git --version
3. 验证Python：python --version 或 python3 --version
4. 验证VSCode：code --version
5. 配置Git用户信息：
   git config --global user.name "你的名字"
   git config --global user.email "你的邮箱@example.com"
6. 验证配置：git config --list | grep user
   [字幕]：验证安装和基本配置

```

### 第六部分：优化配置（11:00-13:00）
```

[画面]：Git Bash配置操作
[配音]：为了让Git Bash更好用，我们做一些优化配置。
[操作]：

1. 防止中文乱码：
   git config --global core.quotepath false
   git config --global gui.encoding utf-8
2. 换行符处理：
   git config --global core.autocrlf true
3. 加速操作：
   git config --global core.fscache true
   git config --global core.preloadindex true
4. 保存凭证：
   git config --global credential.helper store
5. 设置别名（可选）：
   git config --global alias.co checkout
   git config --global alias.br branch
   git config --global alias.ci commit
   git config --global alias.st status
   [字幕]：优化Git配置提升开发体验

```

### 第七部分：美化Git Bash（13:00-14:00）
```

[画面]：编辑.bashrc文件
[配音]：我们还可以美化Git Bash的提示符和添加一些别名。
[操作]：

1. 编辑~/.bashrc文件：code ~/.bashrc
2. 添加以下内容：
   ```bash
   # 颜色提示
   export PS1='\[\033[01;32m\]\u@\h\[\033[00m\]:\[\033[01;34m\]\w\[\033[00m\]\$ '

   # 常用别名
   alias ll='ls -la'
   alias la='ls -A'
   alias l='ls -CF'

   # 历史记录
   export HISTSIZE=10000
   export HISTFILESIZE=20000
   ```
3. 保存文件
4. 使配置生效：source ~/.bashrc
   [字幕]：美化Git Bash界面

```

### 结尾（14:00-15:00）
```

[画面]：成功验证所有配置
[配音]：恭喜！你已经成功安装并配置了Git Bash开发环境。在下一个视频中，我们将学习如何使用这个环境进行项目开发。
[操作]：

1. 展示所有验证成功的命令
2. 显示整洁的Git Bash界面
   [字幕]：环境准备完成！下一个视频：核心工作流
   [结束画面]：培训标题 + 联系方式 + 二维码

```

## 录制注意事项
1. **清晰度**：确保所有文字清晰可见
2. **速度**：关键步骤适当放慢
3. **字幕**：添加关键步骤字幕
4. **标注**：使用鼠标高亮重要选项
5. **错误处理**：如果出错，展示如何解决

## 后期制作
1. 添加片头片尾
2. 添加章节标记
3. 添加关键步骤提示
4. 压缩优化视频大小
5. 添加多语言字幕（可选）

## 发布格式
- 分辨率：1920x1080
- 格式：MP4
- 时长：15分钟
- 文件大小：<200MB
- 字幕：内置中文/英文字幕
```

---

## 🎯 **培训实施建议**

### **培训前准备**：

```markdown
1. 环境检查清单：
   ✅ 培训场地：会议室/在线会议
   ✅ 网络环境：稳定高速
   ✅ 投影设备：正常工作
   ✅ 学员电脑：Windows系统
   ✅ 安装包：提前下载到U盘/网盘

2. 材料准备：
   ✅ 演示文稿：打印或电子版
   ✅ 操作手册：每人一份
   ✅ 练习环境：预先配置好
   ✅ 考核材料：准备充分

3. 人员准备：
   ✅ 主讲师：熟悉所有内容
   ✅ 助教：协助解决问题
   ✅ 技术支持：处理突发问题
```

### **培训日程安排**：

```markdown
上午场（9:00-12:00）：
  9:00-9:30 签到与环境检查
  9:30-10:15 模块1：环境准备
  10:15-10:30 茶歇
  10:30-11:30 模块2：核心工作流
  11:30-12:00 练习与答疑

下午场（13:30-17:00）：
  13:30-14:15 模块3：团队协作
  14:15-15:00 模块4：实战演练
  15:00-15:15 茶歇
  15:15-16:15 综合练习
  16:15-17:00 考核与反馈
```

### **培训效果评估**：

```markdown
1. 即时反馈：
   - 培训结束后问卷调查
   - 现场提问与答疑
   - 练习完成情况统计

2. 短期评估（1周后）：
   - 实际工作中的应用情况
   - 遇到的问题和解决方案
   - 团队协作效率变化

3. 长期评估（1个月后）：
   - 代码质量提升
   - 开发效率提升
   - 团队沟通改善
   - 问题减少情况
```

---

## 📞 **后续支持计划**

### **支持渠道**：

```markdown
1. 即时支持：
   - Teams/Slack频道：#lreso-dev-support
   - 技术支持热线：内线1234
   - 紧急联系人：张三 13800138000

2. 文档支持：
   - 在线文档：https://docs.lreso.example.com
   - 常见问题：https://wiki.lreso.example.com/faq
   - 视频教程：内部培训平台

3. 定期回顾：
   - 每周五下午：代码回顾会
   - 每月第一个周一：流程优化会
   - 每季度：技能提升培训
```

### **持续改进**：

```markdown
1. 反馈收集：
   - 培训反馈表
   - 日常使用问题记录
   - 改进建议收集箱

2. 材料更新：
   - 每月检查文档时效性
   - 每季度更新培训材料
   - 根据新技术调整内容

3. 新人入职：
   - 标准化入职培训包
   - 导师制度（1对1指导）
   - 30天跟进计划
```

---

## 🎉 **总结**

这个完整的培训材料包包含了：

### **四大模块**：

1. **环境准备** - 从零开始搭建开发环境
2. **核心工作流** - 掌握日常开发流程
3. **团队协作** - 学习高效协同工作
4. **实战演练** - 通过练习巩固技能

### **多种形式**：

- 📊 演示文稿（PPT）
- 📖 详细操作手册（PDF）
- 🏋️ 练习任务（实战）
- 🎥 视频教程（录屏）
- 📝 考核材料（测试）

### **关键特点**：

1. **针对性强**：专门为2-3人小团队设计
2. **实用导向**：聚焦日常实际工作场景
3. **循序渐进**：从基础到高级，逐步深入
4. **团队协作**：强调沟通和协作规范
5. **持续支持**：提供完整的后续支持计划

### **预期效果**：

通过一天培训，团队成员将能够：

- ✅ 独立完成开发环境配置
- ✅ 熟练使用Git Bash工作流
- ✅ 有效进行团队协作和代码审查
- ✅ 解决常见开发问题
- ✅ 遵循团队规范流程

这套材料可以直接用于团队培训，也可以根据实际情况进行调整。需要我为您生成具体的培训通知邮件模板或制作宣传海报吗？
