# [file name]: test_utils.py
"""
core模块工具函数测试
测试各种工具函数：时间处理、评估指标、数据处理、文件IO等
"""

import pytest
import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import tempfile
import os
import json
import pickle
import gzip
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).parent.parent))

from src.core.utils import *


class TestTimeUtils:
    """测试时间处理工具"""

    def test_create_time_series(self):
        """测试创建时间序列"""
        # 测试基本创建
        start_time = "2024-01-01"
        time_series = create_time_series(start_time, periods=5, freq="D")

        assert len(time_series) == 5
        assert time_series[0] == pd.Timestamp("2024-01-01")
        assert time_series[-1] == pd.Timestamp("2024-01-05")
        assert time_series.freq == "D"

        # 测试datetime对象
        start_dt = datetime(2024, 1, 1, 10, 30, 0)
        time_series = create_time_series(start_dt, periods=3, freq="H")

        assert len(time_series) == 3
        assert time_series[0] == pd.Timestamp("2024-01-01 10:30:00")
        assert time_series[1] == pd.Timestamp("2024-01-01 11:30:00")

    def test_split_time_range(self):
        """测试分割时间范围"""
        start_time = datetime(2024, 1, 1)
        end_time = datetime(2024, 1, 5)

        intervals = split_time_range(start_time, end_time, freq="D")

        # 应该得到4个区间（1-2, 2-3, 3-4, 4-5）
        assert len(intervals) == 4

        # 检查第一个区间
        first_start, first_end = intervals[0]
        assert first_start == pd.Timestamp("2024-01-01")
        assert first_end == pd.Timestamp("2024-01-02")

        # 检查最后一个区间
        last_start, last_end = intervals[-1]
        assert last_start == pd.Timestamp("2024-01-04")
        assert last_end == pd.Timestamp("2024-01-05")

    def test_is_weekend(self):
        """测试判断周末"""
        # 周一（2024-01-01 是周一）
        monday = datetime(2024, 1, 1)
        assert not is_weekend(monday)

        # 周六
        saturday = datetime(2024, 1, 6)
        assert is_weekend(saturday)

        # 周日
        sunday = datetime(2024, 1, 7)
        assert is_weekend(sunday)

    def test_is_holiday(self):
        """测试判断节假日"""
        test_date = datetime(2024, 1, 1)  # 元旦

        # 测试自定义节假日列表
        holidays = [datetime(2024, 1, 1), datetime(2024, 10, 1)]  # 元旦  # 国庆节

        assert is_holiday(test_date, holidays)

        # 测试非节假日
        non_holiday = datetime(2024, 1, 2)
        assert not is_holiday(non_holiday, holidays)

        # 测试空节假日列表
        assert not is_holiday(test_date, [])


class TestEvaluationMetrics:
    """测试评估指标"""

    def test_calculate_mape(self):
        """测试计算MAPE"""
        # 正常情况
        y_true = np.array([100, 200, 300, 400, 500])
        y_pred = np.array([105, 190, 310, 390, 510])

        mape = calculate_mape(y_true, y_pred)

        # 手动计算验证
        errors = np.abs((y_true - y_pred) / y_true)
        expected_mape = np.mean(errors) * 100

        assert abs(mape - expected_mape) < 0.001

        # 测试包含0值的情况
        y_true_with_zero = np.array([0, 200, 300])
        y_pred_with_zero = np.array([10, 190, 310])

        mape_zero = calculate_mape(y_true_with_zero, y_pred_with_zero)
        # 应该忽略0值
        assert mape_zero < 100  # 合理范围

    def test_calculate_rmse(self):
        """测试计算RMSE"""
        y_true = np.array([1, 2, 3, 4, 5])
        y_pred = np.array([1.1, 1.9, 3.1, 3.9, 5.1])

        rmse = calculate_rmse(y_true, y_pred)

        # 手动计算验证
        expected_rmse = np.sqrt(np.mean((y_true - y_pred) ** 2))

        assert abs(rmse - expected_rmse) < 0.001

    def test_calculate_mae(self):
        """测试计算MAE"""
        y_true = np.array([1, 2, 3, 4, 5])
        y_pred = np.array([1.2, 1.8, 3.2, 3.8, 5.2])

        mae = calculate_mae(y_true, y_pred)

        # 手动计算验证
        expected_mae = np.mean(np.abs(y_true - y_pred))

        assert abs(mae - expected_mae) < 0.001

    def test_calculate_r2(self):
        """测试计算R²"""
        # 完美预测
        y_true = np.array([1, 2, 3, 4, 5])
        y_pred = np.array([1, 2, 3, 4, 5])

        r2_perfect = calculate_r2(y_true, y_pred)
        assert abs(r2_perfect - 1.0) < 0.001

        # 随机预测
        y_pred_random = np.array([2, 3, 4, 5, 6])
        r2_random = calculate_r2(y_true, y_pred_random)

        # R²应该小于1
        assert r2_random < 1.0

        # 测试所有值相同的情况
        y_true_constant = np.array([10, 10, 10, 10, 10])
        y_pred_constant = np.array([10, 10, 10, 10, 10])

        r2_constant = calculate_r2(y_true_constant, y_pred_constant)
        # 当ss_tot为0时，应该返回0
        assert r2_constant == 0.0

    def test_calculate_all_metrics(self):
        """测试计算所有指标"""
        y_true = np.array([100, 200, 300, 400, 500])
        y_pred = np.array([105, 190, 310, 390, 510])

        # 测试所有指标
        metrics = calculate_all_metrics(y_true, y_pred)

        assert "mape" in metrics
        assert "rmse" in metrics
        assert "mae" in metrics
        assert "r2" in metrics

        # 验证各个指标值
        assert metrics["mape"] > 0
        assert metrics["rmse"] > 0
        assert metrics["mae"] > 0
        assert metrics["r2"] <= 1.0

        # 测试指定指标
        selected_metrics = calculate_all_metrics(
            y_true, y_pred, metrics=["mape", "rmse"]
        )

        assert "mape" in selected_metrics
        assert "rmse" in selected_metrics
        assert "mae" not in selected_metrics
        assert "r2" not in selected_metrics


class TestDataProcessingUtils:
    """测试数据处理工具"""

    def test_format_results_to_df(self):
        """测试格式化结果为DataFrame"""
        timestamps = [
            datetime(2024, 1, 1, 10, 0, 0),
            datetime(2024, 1, 1, 11, 0, 0),
            datetime(2024, 1, 1, 12, 0, 0),
        ]

        predictions = np.array([100.5, 105.2, 110.8])
        actuals = np.array([102.0, 104.5, 109.0])
        lower_bounds = np.array([95.0, 98.0, 103.0])
        upper_bounds = np.array([106.0, 112.0, 118.0])

        # 测试基本格式化
        df = format_results_to_df(
            timestamps=timestamps,
            predictions=predictions,
            actuals=actuals,
            lower_bounds=lower_bounds,
            upper_bounds=upper_bounds,
        )

        assert len(df) == 3
        assert "timestamp" in df.columns
        assert "prediction" in df.columns
        assert "actual" in df.columns
        assert "lower_bound" in df.columns
        assert "upper_bound" in df.columns

        # 检查值
        assert df["prediction"].iloc[0] == 100.5
        assert df["actual"].iloc[1] == 104.5
        assert df["lower_bound"].iloc[2] == 103.0

        # 测试带元数据
        metadata = {"model": "ARIMA", "version": "1.0"}
        df_with_metadata = format_results_to_df(
            timestamps=timestamps[:2], predictions=predictions[:2], metadata=metadata
        )

        assert df_with_metadata["model"].iloc[0] == "ARIMA"
        assert df_with_metadata["version"].iloc[1] == "1.0"

    def test_check_required_columns(self):
        """测试检查必需列"""
        df = pd.DataFrame(
            {"col_a": [1, 2, 3], "col_b": ["a", "b", "c"], "col_c": [1.1, 2.2, 3.3]}
        )

        # 测试所有列都存在
        required = ["col_a", "col_b"]
        missing = check_required_columns(df, required)

        assert len(missing) == 0

        # 测试有缺失列
        required_with_missing = ["col_a", "col_b", "col_d", "col_e"]
        missing = check_required_columns(df, required_with_missing)

        assert len(missing) == 2
        assert "col_d" in missing
        assert "col_e" in missing

    def test_validate_dataframe_basic(self):
        """测试基本DataFrame验证"""
        df = pd.DataFrame(
            {
                "numeric": [1, 2, 3, 4, 5],
                "text": ["a", "b", "c", "d", "e"],
                "with_nulls": [1, np.nan, 3, np.nan, 5],
            }
        )

        # 基本验证
        result = validate_dataframe(df)

        assert result["is_valid"] is True
        assert "stats" in result
        assert result["stats"]["rows"] == 5
        assert result["stats"]["columns"] == 3

        # 验证必需列
        result = validate_dataframe(df, required_columns=["numeric", "text"])
        assert result["is_valid"] is True

        result = validate_dataframe(df, required_columns=["numeric", "missing"])
        assert result["is_valid"] is False
        assert "缺失必需列" in str(result["errors"])

    def test_validate_dataframe_with_constraints(self):
        """测试带约束的DataFrame验证"""
        df = pd.DataFrame({"value": [1, 2, 3, 4, 5]})

        # 测试行数约束
        result = validate_dataframe(df, min_rows=3, max_rows=10)
        assert result["is_valid"] is True

        result = validate_dataframe(df, min_rows=10)
        assert result["is_valid"] is False
        assert "行数不足" in str(result["errors"])

        result = validate_dataframe(df, max_rows=3)
        assert result["is_valid"] is False
        assert "行数超过建议值" in str(result["warnings"])

    def test_validate_dataframe_nan_handling(self):
        """测试NaN处理验证"""
        df_with_nan = pd.DataFrame({"col1": [1, np.nan, 3], "col2": [np.nan, "b", "c"]})

        # 不允许NaN
        result = validate_dataframe(df_with_nan, allow_nan=False)
        assert result["is_valid"] is False
        assert "包含NaN值的列" in str(result["errors"])

        # 允许NaN
        result = validate_dataframe(df_with_nan, allow_nan=True)
        assert result["is_valid"] is True

    def test_normalize_data_minmax(self):
        """测试MinMax归一化"""
        data = np.array([10, 20, 30, 40, 50])

        normalized, scaler_info = normalize_data(
            data, method="minmax", feature_range=(0, 1)
        )

        # 检查归一化结果
        assert normalized.min() == 0.0
        assert normalized.max() == 1.0

        # 检查中间值
        assert abs(normalized[2] - 0.5) < 0.001  # 30应该映射到0.5

        # 检查scaler信息
        assert scaler_info["method"] == "minmax"
        assert scaler_info["min"] == 10
        assert scaler_info["max"] == 50
        assert scaler_info["feature_range"] == (0, 1)

        # 测试自定义范围
        normalized_custom, _ = normalize_data(
            data, method="minmax", feature_range=(-1, 1)
        )

        assert normalized_custom.min() == -1.0
        assert normalized_custom.max() == 1.0

    def test_normalize_data_standard(self):
        """测试标准化（Z-Score）"""
        np.random.seed(42)
        data = np.random.normal(100, 10, 1000)  # 均值为100，标准差为10

        normalized, scaler_info = normalize_data(data, method="standard")

        # 标准化后均值应该接近0，标准差接近1
        assert abs(np.mean(normalized)) < 0.1
        assert abs(np.std(normalized) - 1.0) < 0.1

        # 检查scaler信息
        assert scaler_info["method"] == "standard"
        assert abs(scaler_info["mean"] - 100) < 1.0
        assert abs(scaler_info["std"] - 10) < 1.0

        # 测试所有值相同的情况
        constant_data = np.array([5, 5, 5, 5, 5])
        normalized_constant, _ = normalize_data(constant_data, method="standard")

        # 标准差为0，应该返回0
        assert np.all(normalized_constant == 0)

    def test_normalize_data_invalid_method(self):
        """测试无效的归一化方法"""
        data = np.array([1, 2, 3, 4, 5])

        with pytest.raises(ValueError) as exc_info:
            normalize_data(data, method="invalid_method")

        assert "不支持的归一化方法" in str(exc_info.value)


class TestFileIOUtils:
    """测试文件IO工具"""

    def setup_method(self):
        """测试设置"""
        self.temp_dir = tempfile.mkdtemp()

    def teardown_method(self):
        """测试清理"""
        import shutil

        if os.path.exists(self.temp_dir):
            shutil.rmtree(self.temp_dir)

    def test_save_results_json(self):
        """测试保存JSON结果"""
        results = {
            "metrics": {"mape": 5.2, "rmse": 12.3},
            "parameters": {"model": "ARIMA", "window": 24},
            "timestamp": datetime.now(),
        }

        file_path = os.path.join(self.temp_dir, "test_results.json")

        # 保存JSON
        save_results(results, file_path, format="json")

        assert os.path.exists(file_path)

        # 加载并验证
        loaded = load_results(file_path, format="json")

        # 注意：datetime对象会被转换为字符串
        assert loaded["metrics"]["mape"] == 5.2
        assert loaded["parameters"]["model"] == "ARIMA"
        assert "timestamp" in loaded

    def test_save_results_json_gzip(self):
        """测试保存压缩的JSON结果"""
        results = {"data": list(range(1000))}

        file_path = os.path.join(self.temp_dir, "test_results.json.gz")

        # 保存压缩JSON
        save_results(results, file_path, format="json", compress=True)

        assert os.path.exists(file_path)

        # 加载并验证
        loaded = load_results(file_path, format="json")

        assert len(loaded["data"]) == 1000

    def test_save_results_csv(self):
        """测试保存CSV结果"""
        df = pd.DataFrame(
            {
                "timestamp": pd.date_range("2024-01-01", periods=5, freq="H"),
                "value": [100, 105, 110, 108, 112],
                "prediction": [102, 104, 111, 107, 113],
            }
        )

        results = {"df": df}
        file_path = os.path.join(self.temp_dir, "test_results.csv")

        save_results(results, file_path, format="csv")

        assert os.path.exists(file_path)

        # 加载并验证
        loaded = load_results(file_path, format="csv")

        assert len(loaded["df"]) == 5
        assert "timestamp" in loaded["df"].columns

    def test_save_results_pickle(self):
        """测试保存Pickle结果"""
        results = {
            "model": "测试模型",
            "data": np.random.randn(100, 5),
            "metadata": {"version": "1.0"},
        }

        file_path = os.path.join(self.temp_dir, "test_results.pkl")

        save_results(results, file_path, format="pickle")

        assert os.path.exists(file_path)

        # 加载并验证
        loaded = load_results(file_path, format="pickle")

        assert loaded["model"] == "测试模型"
        assert loaded["metadata"]["version"] == "1.0"

    def test_save_results_parquet(self):
        """测试保存Parquet结果"""
        df = pd.DataFrame(
            {
                "feature1": np.random.randn(100),
                "feature2": np.random.randn(100),
                "target": np.random.randn(100),
            }
        )

        results = {"df": df}
        file_path = os.path.join(self.temp_dir, "test_results.parquet")

        save_results(results, file_path, format="parquet")

        assert os.path.exists(file_path)

        # 加载并验证
        loaded = load_results(file_path, format="parquet")

        assert len(loaded["df"]) == 100
        assert "feature1" in loaded["df"].columns

    def test_load_results_auto_format(self):
        """测试自动格式检测"""
        # 测试JSON
        json_results = {"test": "data"}
        json_path = os.path.join(self.temp_dir, "auto_test.json")
        save_results(json_results, json_path, format="json")

        loaded_json = load_results(json_path, format="auto")
        assert loaded_json["test"] == "data"

        # 测试CSV
        df = pd.DataFrame({"col": [1, 2, 3]})
        csv_path = os.path.join(self.temp_dir, "auto_test.csv")
        save_results({"df": df}, csv_path, format="csv")

        loaded_csv = load_results(csv_path, format="auto")
        assert len(loaded_csv["df"]) == 3

        # 测试Pickle
        pickle_path = os.path.join(self.temp_dir, "auto_test.pkl")
        save_results(json_results, pickle_path, format="pickle")

        loaded_pickle = load_results(pickle_path, format="auto")
        assert loaded_pickle["test"] == "data"

        # 测试Parquet
        parquet_path = os.path.join(self.temp_dir, "auto_test.parquet")
        save_results({"df": df}, parquet_path, format="parquet")

        loaded_parquet = load_results(parquet_path, format="auto")
        assert len(loaded_parquet["df"]) == 3

    def test_load_results_nonexistent_file(self):
        """测试加载不存在的文件"""
        file_path = os.path.join(self.temp_dir, "nonexistent.json")

        with pytest.raises(FileNotFoundError) as exc_info:
            load_results(file_path)

        assert "文件不存在" in str(exc_info.value)

    def test_make_serializable(self):
        """测试转换为可序列化格式"""
        from src.core.utils import _make_serializable

        # 测试numpy数组
        np_array = np.array([1, 2, 3, 4, 5])
        serialized = _make_serializable(np_array)
        assert serialized == [1, 2, 3, 4, 5]

        # 测试pandas Series
        series = pd.Series([1.1, 2.2, 3.3])
        serialized = _make_serializable(series)
        assert serialized == [1.1, 2.2, 3.3]

        # 测试pandas DataFrame
        df = pd.DataFrame({"A": [1, 2], "B": ["a", "b"]})
        serialized = _make_serializable(df)
        assert isinstance(serialized, list)
        assert len(serialized) == 2

        # 测试datetime
        dt = datetime(2024, 1, 1, 10, 30, 0)
        serialized = _make_serializable(dt)
        assert serialized == "2024-01-01T10:30:00"

        # 测试嵌套结构
        nested = {
            "array": np.array([1, 2, 3]),
            "timestamp": datetime.now(),
            "nested_dict": {"value": 42},
        }

        serialized = _make_serializable(nested)
        assert isinstance(serialized, dict)
        assert isinstance(serialized["array"], list)
        assert isinstance(serialized["timestamp"], str)


class TestCacheUtils:
    """测试缓存工具"""

    def test_memoize_with_ttl(self):
        """测试带TTL的缓存装饰器"""
        call_count = 0

        @memoize_with_ttl(ttl=1)  # 1秒TTL
        def expensive_function(x, y=0):
            nonlocal call_count
            call_count += 1
            return x * 2 + y

        # 第一次调用
        result1 = expensive_function(10, y=5)
        assert result1 == 25  # 10*2 + 5
        assert call_count == 1

        # 立即再次调用相同参数（应该命中缓存）
        result2 = expensive_function(10, y=5)
        assert result2 == 25
        assert call_count == 1  # 没有增加

        # 调用不同参数
        result3 = expensive_function(20, y=10)
        assert result3 == 50  # 20*2 + 10
        assert call_count == 2

        # 测试缓存过期
        import time

        time.sleep(1.1)  # 等待超过TTL

        # 再次调用应该重新计算
        result4 = expensive_function(10, y=5)
        assert result4 == 25
        assert call_count == 3  # 增加了

    def test_generate_cache_key(self):
        """测试生成缓存键"""

        # 这个函数是内部的，但我们通过装饰器间接测试它
        @memoize_with_ttl(ttl=10)
        def test_func(a, b, c=0):
            return a + b + c

        # 多次调用相同参数
        result1 = test_func(1, 2, c=3)
        result2 = test_func(1, 2, c=3)

        assert result1 == result2

        # 不同参数应该有不同缓存键
        result3 = test_func(1, 2, c=4)
        assert result3 != result1


class TestDecorators:
    """测试装饰器"""

    def test_time_execution(self):
        """测试计时装饰器"""
        import time

        @time_execution
        def slow_function():
            time.sleep(0.1)
            return "完成"

        result = slow_function()

        assert result == "完成"
        # 装饰器应该记录执行时间

    def test_suppress_warnings(self):
        """测试抑制警告装饰器"""
        import warnings

        @suppress_warnings
        def function_with_warnings():
            warnings.warn("这是测试警告", UserWarning)
            return "完成"

        # 应该不显示警告
        result = function_with_warnings()

        assert result == "完成"

    def test_validate_arguments(self):
        """测试参数验证装饰器"""

        @validate_arguments
        def typed_function(x: int, y: str, z: float = 1.5) -> str:
            return f"{x}-{y}-{z}"

        # 正确类型
        result = typed_function(10, "test", 2.5)
        assert result == "10-test-2.5"

        # 错误类型
        with pytest.raises(TypeError) as exc_info:
            typed_function("not_an_int", "test")

        assert "类型错误" in str(exc_info.value) or "参数 'x'" in str(exc_info.value)

        # 测试Optional类型
        from typing import Optional

        @validate_arguments
        def optional_function(x: Optional[int] = None) -> str:
            return f"x={x}"

        result = optional_function()
        assert result == "x=None"

        result = optional_function(42)
        assert result == "x=42"


class TestOtherUtils:
    """测试其他工具函数"""

    def test_get_memory_usage(self):
        """测试获取内存使用量"""
        # 测试DataFrame
        df = pd.DataFrame(
            {
                "col1": np.random.randn(1000),
                "col2": np.random.randn(1000),
                "col3": ["text"] * 1000,
            }
        )

        memory_str = get_memory_usage(df)

        assert "KB" in memory_str or "MB" in memory_str
        assert memory_str.endswith("B")

        # 测试numpy数组
        np_array = np.random.randn(10000)
        memory_str = get_memory_usage(np_array)

        assert "KB" in memory_str or "B" in memory_str

        # 测试其他对象
        test_dict = {"key": "value" * 1000}
        memory_str = get_memory_usage(test_dict)

        assert memory_str is not None

    def test_batch_generator(self):
        """测试批量生成器"""
        data = np.array(range(100))

        batch_sizes = []
        total_items = 0

        for batch in batch_generator(data, batch_size=23):
            batch_sizes.append(len(batch))
            total_items += len(batch)

        # 验证总数
        assert total_items == 100

        # 验证批次大小（最后一个批次可能较小）
        assert all(size <= 23 for size in batch_sizes)
        assert sum(batch_sizes) == 100

        # 最后一个批次的大小
        last_batch_size = batch_sizes[-1]
        assert last_batch_size == 100 % 23 if 100 % 23 != 0 else 23

    def test_set_random_seed(self):
        """测试设置随机种子"""
        import random

        # 设置随机种子
        set_random_seed(42)

        # 生成一些随机数
        random_numbers = [random.random() for _ in range(5)]

        # 重置种子并再次生成
        set_random_seed(42)
        random_numbers_again = [random.random() for _ in range(5)]

        # 应该得到相同的序列
        assert random_numbers == random_numbers_again

        # 测试numpy随机性
        np.random.seed(42)  # 先设置一个不同的种子
        np_numbers = np.random.randn(5)

        set_random_seed(42)  # 再次设置
        np_numbers_again = np.random.randn(5)

        # numpy随机数也应该相同
        assert np.allclose(np_numbers, np_numbers_again)


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
