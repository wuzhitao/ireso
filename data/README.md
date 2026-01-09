## 📊 **数据生成使用指南**

### **1. 快速生成数据**

```bash
# 生成30天，15分钟间隔的样本数据
python scripts/data_generator.py --days 30 --interval 15

# 生成90天数据，从指定日期开始
python scripts/data_generator.py --start-date 2023-01-01 --days 90 --interval 15

# 生成数据并可视化
python scripts/data_generator.py --days 30 --interval 15 --visualize
```

### **2. 使用快速启动脚本**

```bash
# 生成数据并测试
python scripts/quick_start.py --all

# 只生成数据
python scripts/quick_start.py --generate --days 60

# 测试数据加载
python scripts/quick_start.py --test-load --forecast-hours 48

# 分析数据特征
python scripts/quick_start.py --analyze
```

### **3. 在代码中使用**

```python
# 导入数据生成器
from scripts.data_generator import TimeSeriesDataGenerator

# 创建生成器
generator = TimeSeriesDataGenerator(
    start_date="2023-01-01",
    days=30,
    interval_minutes=15
)

# 生成所有数据
data = generator.generate_all_data()

# 获取负荷数据
load_df = data['load']
print(f"负荷数据形状: {load_df.shape}")
print(f"负荷范围: {load_df['load_mw'].min():.2f} - {load_df['load_mw'].max():.2f} MW")
```

### **4. 使用高级数据加载器**

```python
dat# 导入数据加载器
from src.data_processing.data_loader import AdvancedDataLoader

# 创建加载器
loader = AdvancedDataLoader(interval_minutes=15)

# 加载数据
load_df = loader.load_15min_data("load", days=7)
pv_df = loader.load_15min_data("pv", days=7)
price_df = loader.load_15min_data("price", days=7)

# 创建多变量数据集用于48小时预测
dataset = loader.load_multivariate_dataset(
    lookback_days=7,      # 回看7天
    forecast_hours=48     # 预测48小时
)

X_train = dataset['X_train']  # 输入序列
y_train = dataset['y_train']  # 输出序列
```

---

## 📈 **生成的数据特征**

### **负荷数据特征**

* **时间间隔** : 15分钟
* **数据范围** : 0-100 MW
* **日周期性** : 明显的峰谷模式
* **周周期性** : 工作日/周末差异
* **季节趋势** : 冬季较高，夏季较低
* **节假日** : 特殊日期负荷降低
* **尖峰负荷** : 模拟特殊事件

### **光伏数据特征**

* **时间间隔** : 15分钟
* **数据范围** : 0-25 MW
* **日周期性** : 白天发电，夜间为零
* **季节影响** : 夏季发电量高
* **天气波动** : 云层遮挡影响
* **非线性** : 太阳角度影响

### **电价数据特征**

* **时间间隔** : 15分钟
* **数据范围** : 100-1200 元/MWh
* **峰谷电价** : 明显的峰谷时段
* **工作日/周末** : 周末电价较低
* **季节影响** : 冬季电价较高
* **市场波动** : 模拟市场事件
* **尖峰电价** : 需求响应事件

---

## 🔧 **自定义数据生成**

### **修改生成参数**

```python
generator = TimeSeriesDataGenerator(
    start_date="2023-06-01",    # 夏季开始
    days=180,                   # 半年数据
    interval_minutes=15         # 15分钟间隔
)

# 自定义负荷参数
base_load = 60.0  # MW (提高基础负荷)
max_pv_capacity = 30.0  # MW (提高光伏容量)
base_price = 600.0  # 元/MWh (提高基础电价)
```

### **添加自定义模式**

```python
# 在 generate_load_data 方法中添加自定义模式
def add_custom_pattern(self, load_data):
    """添加自定义负荷模式"""
    # 例如：添加每周三的特殊模式
    for day in range(self.days):
        if (self.start_date + timedelta(days=day)).weekday() == 2:  # 周三
            day_start = day * self.points_per_day
            # 在周三下午添加额外负荷
            extra_load_time = day_start + 60  # 15:00
            if extra_load_time < len(load_data):
                load_data[extra_load_time:extra_load_time+4] *= 1.2  # 增加20%
    return load_data
```

这个完整的数据生成器系统提供了：

1. **灵活的参数配置** : 可自定义天数、时间间隔、起始日期
2. **真实的数据模式** : 包含日/周/季节周期性、节假日、天气影响
3. **完整的特征工程** : 滞后特征、滚动统计、时间特征
4. **可视化支持** : 自动生成数据可视化图表
5. **多格式输出** : CSV数据文件和JSON元数据
6. **易于集成** : 可直接用于机器学习模型训练

您可以根据具体需求调整生成参数，创建不同规模和时间特征的历史样本数据集。
