# 源网荷储组合优化系统 - 第一阶段MVP

## 📋 项目概述

本项目是源网荷储组合优化系统的第一阶段实现，专注于**基础预测**和**日前优化**功能。系统采用模块化设计，支持可扩展性，为后续阶段开发奠定基础。

## 🎯 核心功能

### 1. 预测模块

- **多模型预测**: 支持SVM、随机森林、XGBoost
- **场景聚类**: 基于K-means的场景识别
- **模型融合**: 加权平均融合策略
- **置信区间**: 提供预测不确定性量化

### 2. 日前优化模块

- **混合整数线性规划**: 储能充放电优化
- **成本最小化**: 考虑购电成本和售电收入
- **约束处理**: 储能约束、电网约束、运行约束
- **多目标优化**: 成本、峰值削减、可再生能源消纳

## 🚀 快速开始

### 环境要求

- Python 3.8+
- pip包管理器

### 安装步骤

1. **克隆仓库**

```bash
git clone <repository-url>
cd phase1_mvp
```

2. **创建虚拟环境**

```bash
# Windows
python -m venv venv
.\venv\Scripts\activate

# Linux/Mac
python3 -m venv venv
source venv/bin/activate
```

3. **安装依赖**

```
pip install -r requirements.txt
```

4. **初始化数据**

```
python main.py forecast --data-type load --train
python main.py forecast --data-type pv --train
python main.py forecast --data-type price --train
```

### 运行示例

1. **执行预测**

```
# 负荷预测
python main.py forecast --data-type load --hours 24

# 光伏预测
python main.py forecast --data-type pv --hours 24

# 电价预测
python main.py forecast --data-type price --hours 24
```

2. **执行优化**

```
# 使用预测数据优化
python main.py optimize

# 使用示例数据优化（测试用）
python main.py optimize --sample --visualize
```

3. **启动API服务器**

```
python main.py server
# 或直接运行
python src/interfaces/api_server.py
```

## 📊 API接口

系统提供REST API接口：

### 预测服务

* `POST /forecast/load` - 负荷预测
* `POST /forecast/pv` - 光伏预测
* `POST /forecast/price` - 电价预测

### 优化服务

* `POST /optimize/day-ahead` - 日前优化调度
* `GET /optimize/sample` - 示例数据优化

### 系统状态

* `GET /health` - 健康检查
* `GET /config/forecasting` - 获取预测配置
* `GET /config/optimization` - 获取优化配置

## 🏗️ 项目结构

```
phase1_mvp/
├── config/              # 配置文件
├── data/               # 数据目录
├── src/                # 源代码
│   ├── core/           # 核心工具
│   ├── data_processing/# 数据处理
│   ├── forecasting/    # 预测模块
│   ├── optimization/   # 优化模块
│   └── interfaces/     # API接口
├── tests/              # 测试代码
├── models/             # 模型存储
├── logs/               # 日志文件
├── results/            # 结果输出
└── scripts/            # 辅助脚本
```

## ⚙️ 配置说明

### 预测配置 (`config/forecasting.yaml`)

```
forecasting:
  models:
    - name: "xgboost"      # 模型名称
      enabled: true        # 是否启用
      params:              # 模型参数
        n_estimators: 100
        max_depth: 6
```

### 优化配置 (`config/optimization.yaml`)

```
optimization:
  storage:
    capacity_kwh: 1000.0   # 储能容量
    power_kw: 500.0        # 额定功率
    min_soc: 0.1          # 最小SOC
    max_soc: 0.9          # 最大SOC
```

## 🧪 运行测试

```
# 运行所有测试
python main.py test

# 运行单元测试
python main.py test --unit

# 运行集成测试
python main.py test --integration
```

## 📈 输出结果

* **预测结果** : `./results/forecast_*.csv`
* **优化结果** : `./results/optimization_*.csv`
* **调度计划** : `./results/schedule_*.csv`
* **可视化图表** : `./results/*_visualization.png`

## 🔧 开发指南

### 添加新预测模型

1. 在 `src/forecasting/classical_models.py` 中添加新类
2. 继承 `BasePredictor` 基类
3. 在配置文件中启用模型

### 扩展优化功能

1. 修改 `src/optimization/day_ahead_optimizer.py`
2. 添加新的约束或目标函数
3. 更新配置文件

### 添加新API接口

1. 在 `src/interfaces/api_server.py` 中添加新端点
2. 定义请求/响应模型
3. 实现业务逻辑

## 🐛 故障排除

### 常见问题

1. **依赖安装失败**
   * 确保Python版本 >= 3.8
   * 使用国内镜像源: `pip install -i https://pypi.tuna.tsinghua.edu.cn/simple -r requirements.txt`
2. **优化求解失败**
   * 检查PuLP和CBC求解器是否正确安装
   * 尝试减小问题规模或放宽约束
3. **预测准确率低**
   * 检查数据质量和特征工程
   * 调整模型参数或尝试不同模型

### 获取帮助

* 查看日志文件: `./logs/源网荷储系统_*.log`
* 运行健康检查: `GET /health`
* 查阅API文档: 启动服务器后访问 `http://localhost:8000/docs`

## 📚 技术栈

* **数据处理** : pandas, numpy, scipy
* **机器学习** : scikit-learn, xgboost
* **优化求解** : PuLP, OR-Tools
* **API服务** : FastAPI, uvicorn
* **配置管理** : PyYAML
* **测试框架** : pytest

## 🗺️ 后续开发路线

### 第二阶段（实时修正）

* 滚动优化窗口
* 实时偏差修正
* 紧急响应策略

### 第三阶段（市场报价）

* 多市场报价策略
* 风险评估与管理
* 报价文件生成

### 第四阶段（系统集成）

* 全流程自动化
* 深度学习模型集成
* 分布式计算支持

## 📄 许可证

本项目采用MIT许可证 - 查看 [LICENSE](https://license/) 文件了解详情。

## 🤝 贡献指南

欢迎提交Issue和Pull Request！

1. Fork项目
2. 创建功能分支
3. 提交更改
4. 推送到分支
5. 创建Pull Request

```
---

## 🎯 **第一阶段MVP完成清单**

✅ **预测模块**
- [x] 数据加载与清洗
- [x] 异常检测与处理
- [x] 特征工程
- [x] 多模型训练（SVM、RF、XGBoost）
- [x] 场景聚类分析
- [x] 模型融合策略
- [x] 置信区间计算
- [x] 预测验证与重训练机制

✅ **优化模块**
- [x] 日前优化模型构建
- [x] 储能约束建模
- [x] 电网约束建模
- [x] MILP求解器集成
- [x] 松弛求解策略
- [x] 结果后处理
- [x] 性能指标计算
- [x] 可视化输出

✅ **系统集成**
- [x] REST API服务
- [x] 健康检查端点
- [x] 配置管理系统
- [x] 统一日志记录
- [x] 命令行接口
- [x] 批量处理支持
- [x] 跨平台兼容

✅ **测试验证**
- [x] 单元测试框架
- [x] 集成测试用例
- [x] 错误处理机制
- [x] 性能基准测试

✅ **文档支持**
- [x] 项目说明文档
- [x] API接口文档
- [x] 配置说明文档
- [x] 部署指南
- [x] 开发指南

---

## 🚀 **部署与运行**

### 本地开发环境
```bash
# 1. 克隆项目
git clone <repository-url>
cd phase1_mvp

# 2. 创建虚拟环境
python -m venv venv

# 3. 激活虚拟环境
# Windows:
venv\Scripts\activate
# Linux/Mac:
source venv/bin/activate

# 4. 安装依赖
pip install -r requirements.txt

# 5. 初始化数据
python main.py forecast --data-type load --train

# 6. 启动服务
python main.py server
```

### Docker部署

```
# 1. 构建镜像
docker build -t source-grid-load-storage .

# 2. 运行容器
docker run -p 8000:8000 source-grid-load-storage
```

### 生产环境建议

1. 使用Nginx作为反向代理
2. 配置Gunicorn作为WSGI服务器
3. 设置环境变量配置文件
4. 配置日志轮转
5. 设置监控告警

---

这个第一阶段MVP实现提供了完整的**预测+优化**核心功能，具有以下特点：

1. **完整的端到端流程** : 从数据加载到优化结果输出
2. **模块化设计** : 易于扩展和维护
3. **生产就绪** : 包含日志、配置、错误处理
4. **API优先** : 提供完整的REST接口
5. **测试覆盖** : 包含单元测试和集成测试
6. **文档齐全** : 包含部署和开发指南

这个实现可以直接用于实际项目开发，为后续阶段打下坚实基础。
