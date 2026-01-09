# 🚀 Git Bash快速开始

## 1. 环境准备
```bash
# 运行环境初始化脚本
./scripts/git-setup.sh

# 检查环境
./scripts/check-env.sh
```

## 2. 设置远程仓库

```bash
# 添加远程仓库（替换为你的仓库地址）
git remote add origin https://github.com/你的团队/ireso-mvp.git

# 首次推送
git push -u origin main
git push -u origin develop
```

## 3. 日常开发

```bash
# 开始新功能
ireso-start fix-bug-123

# 开发完成后
ireso-finish

# 更新代码
ireso-update

# 查看状态
ireso-status
```

## 4. 部署测试

```bash
# 运行部署检查
ireso-deploy
```

## 💡 快捷命令

* `ireso-start <任务>` - 开始新功能
* `ireso-finish` - 完成任务
* `ireso-update` - 更新代码
* `ireso-status` - 查看状态
* `ireso-deploy` - 部署测试
