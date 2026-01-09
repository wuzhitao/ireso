"""
配置模块初始化文件
"""

from pathlib import Path

# 配置文件目录路径
CONFIG_DIR = Path(__file__).parent

# 配置文件路径
BASE_CONFIG = CONFIG_DIR / "base.yaml"
FORECAST_CONFIG = CONFIG_DIR / "forecasting.yaml"
OPTIMIZATION_CONFIG = CONFIG_DIR / "optimization.yaml"


def check_config_files():
    """检查配置文件是否存在"""
    missing_files = []

    for config_file, config_name in [
        (BASE_CONFIG, "base.yaml"),
        (FORECAST_CONFIG, "forecasting.yaml"),
        (OPTIMIZATION_CONFIG, "optimization.yaml"),
    ]:
        if not config_file.exists():
            missing_files.append(config_name)

    if missing_files:
        raise FileNotFoundError(
            f"缺少配置文件: {', '.join(missing_files)}。"
            f"请从config/目录复制对应的.example文件并重命名。"
        )

    return True


# 创建配置文件模板函数
def create_config_templates():
    """创建配置文件模板"""
    base_template = """# 基础配置
project:
  name: "源网荷储优化系统 - 第一阶段MVP"
  version: "1.0.0"

environment: "development"

paths:
  data_dir: "./data"
  logs_dir: "./logs"
  models_dir: "./models"

time:
  timezone: "Asia/Shanghai"
  forecast_horizon: 24  # 预测时长（小时）
  granularity: 60  # 时间粒度（分钟）
  
api:
  host: "0.0.0.0"
  port: 8000
  debug: true

database:
  enabled: false  # 第一阶段使用文件存储
  type: "sqlite"
  path: "./data/database.db"
"""

    forecast_template = """# 预测模块配置
forecasting:
  models:
    - name: "xgboost"
      enabled: true
      params:
        n_estimators: 100
        max_depth: 6
        learning_rate: 0.1
    - name: "random_forest"
      enabled: true
      params:
        n_estimators: 100
        max_depth: 10
    - name: "svr"
      enabled: true
      params:
        kernel: "rbf"
        C: 1.0
        gamma: "scale"
  
  training:
    train_test_split: 0.8
    cross_validation: true
    cv_folds: 5
  
  validation:
    mape_threshold: 10.0  # MAPE阈值，超过则重训练
    retrain_interval_hours: 24
  
  clustering:
    method: "kmeans"
    n_clusters: 3
    features: ["hour", "day_of_week", "month", "is_holiday"]
  
  output:
    confidence_level: 0.95
    include_interval: true
"""

    optimization_template = """# 优化模块配置
optimization:
  storage:
    capacity_kwh: 1000.0  # 储能容量（kWh）
    power_kw: 500.0  # 额定功率（kW）
    min_soc: 0.1  # 最小SOC（0-1）
    max_soc: 0.9  # 最大SOC（0-1）
    efficiency_charge: 0.95  # 充电效率
    efficiency_discharge: 0.95  # 放电效率
    initial_soc: 0.5  # 初始SOC
  
  grid:
    max_purchase_power: 1000.0  # 最大购电功率（kW）
    max_sell_power: 500.0  # 最大售电功率（kW）
  
  market:
    buy_price_forecast: [0.5, 0.48, 0.45, 0.42, 0.4, 0.38, 0.4, 0.45, 0.5, 0.55, 0.6, 0.65, 0.7, 0.68, 0.65, 0.62, 0.6, 0.65, 0.7, 0.75, 0.8, 0.85, 0.8, 0.7]
    sell_price_forecast: [0.45, 0.43, 0.4, 0.37, 0.35, 0.33, 0.35, 0.4, 0.45, 0.5, 0.55, 0.6, 0.65, 0.63, 0.6, 0.57, 0.55, 0.6, 0.65, 0.7, 0.75, 0.8, 0.75, 0.65]
  
  solver:
    name: "pulp_cbc"  # 或 "ortools"
    time_limit_seconds: 300
    mip_gap: 0.01
  
  objective:
    weights:
      cost: 1.0  # 成本权重
      peak_shaving: 0.3  # 削峰填谷权重
      soc_penalty: 0.1  # SOC越限惩罚权重
"""

    return {
        "base.yaml": base_template,
        "forecasting.yaml": forecast_template,
        "optimization.yaml": optimization_template,
    }


__all__ = [
    "CONFIG_DIR",
    "BASE_CONFIG",
    "FORECAST_CONFIG",
    "OPTIMIZATION_CONFIG",
    "check_config_files",
    "create_config_templates",
]
