# 🎯 Git Bash团队速查卡

## 🔄 每日工作流

```text
早上开始:
ireso-update # 更新代码
ireso-status # 查看状态

开发功能:
ireso-start 功能名 # 开始
...编写代码...
git add . && git commit -m "描述 [phase:1]" # 提交
ireso-deploy # 测试
ireso-finish # 完成

晚上结束:
git push origin 当前分支 # 备份工作

```

## 📝 提交规范

```text
<类型缩写>(模块缩写):<简单描述> [phase:1]

示例：
fix(predict): 修复预测模块bug [phase:1]
feat(auth): 添加用户认证功能 [phase:1]
docs(api): 更新API文档 [phase:1]
```

## 🛠️ 常用命令

```bash
# Git基础
git status              # 查看状态
git log --oneline -10   # 查看历史
git diff                # 查看更改

# 分支管理
git branch -a           # 查看所有分支
git checkout 分支名      # 切换分支
git branch -d 分支名     # 删除分支

# 冲突解决
git stash               # 保存当前工作
git pull                # 获取更新
git stash pop           # 恢复工作
# 手动解决冲突...
git add .
git commit -m "解决冲突 [phase:1]"
```

## ⚠️ 重要规则

1. ✅  **必须** ：提交消息包含 [phase:1]
2. ✅  **必须** ：提交前运行 ireso-deploy
3. ✅  **必须** ：功能完成后立即 ireso-finish
4. ❌  **禁止** ：直接在main分支开发
5. ❌  **禁止** ：提交大于10MB的文件

## 🆘 紧急情况

```text
# 1. 代码丢失
git reflog              # 查看操作历史
git reset --hard HEAD@{1} # 恢复

# 2. 误提交大文件
# 使用BFG或git filter-branch清理

# 3. 环境问题
./scripts/git-setup.sh   # 重新初始化
./scripts/check-env.sh   # 检查环境
```

## 📞 团队支持

* **技术负责人** ：张三 (@zhangsan)
* **Git问题** ：#ireso-git-support
* **文档** ：docs/gitbash/ 目录
* **仓库** ：[https://github.com/](https://github.com/)你的团队/ireso-mvp
```
# 添加到Git

git add GITBASH_CHEATSHEET.md
git commit -m "docs: 添加Git Bash速查卡 [phase:1]"

# 推送到远程

git push origin main develop

**text**

```
---

## 🎯 **Git Bash专用方案特点**

### **核心优势**：
1. **统一环境**：所有成员使用Git Bash，无环境差异
2. **极简流程**：2分支 + 4个核心命令
3. **智能脚本**：自动处理常见任务
4. **团队友好**：内置快捷命令和检查

### **文件结构**：
```

ireso-mvp/
├── scripts/ # Git Bash专用
│ ├── git-setup.sh # 环境初始化
│ ├── git-workflow.sh # 核心工作流 (iros-start/finish)
│ ├── deploy.sh # 部署检查 (iros-deploy)
│ └── check-env.sh # 环境检查
├── docs/gitbash/ # Git Bash专用文档
├── .githooks/ # Git钩子（简化检查）
├── GITBASH_CHEATSHEET.md # 团队速查卡
└── ...你的项目文件

**text**

```
### **团队协作流程**：

#### **新成员加入（5分钟）**：
```bash
# 1. 克隆项目
git clone https://github.com/团队/ireso-mvp.git
cd ireso-mvp

# 2. 初始化环境
./scripts/git-setup.sh

# 3. 检查环境
./scripts/check-env.sh

# 4. 开始第一个任务
ireso-start hello-world
```

#### **日常开发（标准流程）** ：

**bash**

```
# 1. 开始功能
ireso-start optimize-forecast

# 2. 开发与提交
# ...编写代码...
git add .
git commit -m "优化预测算法准确率 [phase:1]"

# 3. 运行测试
ireso-deploy

# 4. 完成任务
ireso-finish
```

#### **团队同步** ：

**bash**

```
# 每天早上
ireso-update    # 获取最新代码
ireso-status    # 查看团队进展

# 每天晚上
git push origin 当前分支  # 备份工作
```

---

## 📊 **方案对比**

| 特性               | Git Bash专用方案 | 传统方案      |
| ------------------ | ---------------- | ------------- |
| **环境要求** | 只需Git Bash     | 多种终端/配置 |
| **学习成本** | 30分钟           | 2-3天         |
| **命令数量** | 4个核心命令      | 20+命令       |
| **团队统一** | 100%一致         | 环境差异大    |
| **错误处理** | 内置智能检查     | 手动调试      |

---

## 🚀 **立即开始使用**

### **第一步：项目经理初始化**

**bash**

```
# 1. 运行初始化脚本
./scripts/git-setup.sh

# 2. 设置远程仓库
git remote add origin https://github.com/你的团队/ireso-mvp.git

# 3. 首次推送
git push -u origin main
git push -u origin develop

# 4. 分享仓库链接给团队成员
```

### **第二步：团队成员加入**

**bash**

```
# 1. 克隆项目
git clone https://github.com/你的团队/ireso-mvp.git
cd ireso-mvp

# 2. 运行一次初始化
./scripts/git-setup.sh

# 3. 查看速查卡
cat GITBASH_CHEATSHEET.md

# 4. 开始开发！
ireso-start first-task
```

### **第三步：日常维护**

**bash**

```
# 每月检查一次
./scripts/check-env.sh  # 环境健康检查
./scripts/deploy.sh     # 部署流程测试

# 更新文档（如果有变更）
git add docs/
git commit -m "docs: 更新团队文档 [phase:1]"
git push origin develop
```

---

## 🎉 **总结**

这个Git Bash专用方案实现了：

### **极简化** ：

* ✅  **2个分支** ：main + develop
* ✅  **4个命令** ：start/finish/update/status
* ✅  **1个脚本** ：完成80%日常工作
* ✅  **0配置** ：开箱即用

### **团队化** ：

* ✅  **统一环境** ：所有人都用Git Bash
* ✅  **标准化流程** ：相同的工作流
* ✅  **内置检查** ：自动防止常见错误
* ✅  **快速上手** ：新人30分钟投入开发

### **专业化** ：

* ✅  **Git Bash优化** ：专门为Windows开发优化
* ✅  **智能脚本** ：自动处理复杂操作
* ✅  **完整文档** ：从安装到高级技巧
* ✅  **持续集成就绪** ：已有基础CI配置

 **核心思想** ：让团队专注于业务开发，而不是Git操作。所有复杂的Git流程都被封装在简单的脚本命令中。
