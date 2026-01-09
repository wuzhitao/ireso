# 源网荷储组合优化系统 - 依赖安装脚本 (Windows)
# 使用方法: 以管理员身份运行PowerShell，执行: .\install_deps.ps1

Write-Host "=========================================" -ForegroundColor Cyan
Write-Host "源网荷储组合优化系统 - 依赖安装脚本" -ForegroundColor Cyan
Write-Host "=========================================" -ForegroundColor Cyan

# 检查Python版本
Write-Host "检查Python版本..." -ForegroundColor Yellow
$pythonVersion = & python -c "import sys; print(f'{sys.version_info.major}.{sys.version_info.minor}')" 2>$null

if (-not $pythonVersion) {
    Write-Host "✗ 未找到Python，请先安装Python 3.8+" -ForegroundColor Red
    exit 1
}

$requiredVersion = 3.8
if ([float]$pythonVersion -ge $requiredVersion) {
    Write-Host "✓ Python版本满足要求: $pythonVersion" -ForegroundColor Green
} else {
    Write-Host "✗ Python版本过低，要求 >= $requiredVersion，当前: $pythonVersion" -ForegroundColor Red
    exit 1
}

# 检查pip
Write-Host "检查pip..." -ForegroundColor Yellow
if (Get-Command pip -ErrorAction SilentlyContinue) {
    Write-Host "✓ pip已安装" -ForegroundColor Green
    $pipCmd = "pip"
} else {
    Write-Host "✗ pip未安装，正在安装pip..." -ForegroundColor Yellow
    & python -m ensurepip --upgrade
    $pipCmd = "pip"
}

# 创建虚拟环境
Write-Host "创建虚拟环境..." -ForegroundColor Yellow
if (-not (Test-Path "venv")) {
    & python -m venv venv
    Write-Host "✓ 虚拟环境创建成功" -ForegroundColor Green
} else {
    Write-Host "✓ 虚拟环境已存在" -ForegroundColor Green
}

# 激活虚拟环境
Write-Host "激活虚拟环境..." -ForegroundColor Yellow
if (Test-Path "venv\Scripts\Activate.ps1") {
    & .\venv\Scripts\Activate.ps1
} else {
    Write-Host "警告: 无法激活虚拟环境，请手动激活" -ForegroundColor Yellow
}

# 升级pip
Write-Host "升级pip..." -ForegroundColor Yellow
& $pipCmd install --upgrade pip

# 安装依赖
Write-Host "安装项目依赖..." -ForegroundColor Yellow
& $pipCmd install -r requirements.txt

# 检查关键依赖
Write-Host "检查关键依赖..." -ForegroundColor Yellow

function Check-Dependency {
    param([string]$moduleName)
    
    try {
        & python -c "import $moduleName" 2>$null
        Write-Host "✓ $moduleName 安装成功" -ForegroundColor Green
        return $true
    } catch {
        Write-Host "✗ $moduleName 安装失败" -ForegroundColor Red
        return $false
    }
}

Write-Host "检查核心依赖..." -ForegroundColor Yellow
Check-Dependency "numpy"
Check-Dependency "pandas"
Check-Dependency "scipy"

Write-Host "检查机器学习依赖..." -ForegroundColor Yellow
Check-Dependency "sklearn"
Check-Dependency "xgboost"

Write-Host "检查优化求解依赖..." -ForegroundColor Yellow
Check-Dependency "pulp"

Write-Host "检查API依赖..." -ForegroundColor Yellow
Check-Dependency "fastapi"
Check-Dependency "uvicorn"

# 创建必要目录
Write-Host "创建项目目录..." -ForegroundColor Yellow
New-Item -ItemType Directory -Force -Path "data\sample" | Out-Null
New-Item -ItemType Directory -Force -Path "models\forecasting" | Out-Null
New-Item -ItemType Directory -Force -Path "models\clustering" | Out-Null
New-Item -ItemType Directory -Force -Path "logs" | Out-Null
New-Item -ItemType Directory -Force -Path "results" | Out-Null

# 检查配置文件
Write-Host "检查配置文件..." -ForegroundColor Yellow
if (-not (Test-Path "config\base.yaml")) {
    Write-Host "警告: config\base.yaml 不存在，请手动创建" -ForegroundColor Yellow
}

if (-not (Test-Path "config\forecasting.yaml")) {
    Write-Host "警告: config\forecasting.yaml 不存在，请手动创建" -ForegroundColor Yellow
}

if (-not (Test-Path "config\optimization.yaml")) {
    Write-Host "警告: config\optimization.yaml 不存在，请手动创建" -ForegroundColor Yellow
}

Write-Host ""
Write-Host "=========================================" -ForegroundColor Cyan
Write-Host "安装完成！" -ForegroundColor Green
Write-Host "=========================================" -ForegroundColor Cyan
Write-Host ""
Write-Host "使用以下命令激活虚拟环境:" -ForegroundColor White
Write-Host "  .\venv\Scripts\Activate" -ForegroundColor Gray
Write-Host ""
Write-Host "运行测试:" -ForegroundColor White
Write-Host "  python main.py test --unit" -ForegroundColor Gray
Write-Host ""
Write-Host "启动API服务器:" -ForegroundColor White
Write-Host "  python main.py server" -ForegroundColor Gray
Write-Host ""
Write-Host "执行预测示例:" -ForegroundColor White
Write-Host "  python main.py forecast --data-type load --hours 24" -ForegroundColor Gray
Write-Host ""
Write-Host "执行优化示例:" -ForegroundColor White
Write-Host "  python main.py optimize --sample --visualize" -ForegroundColor Gray