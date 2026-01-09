import numpy as np
import pandas as pd
from datetime import datetime, timedelta
from typing import List, Dict, Any, Tuple, Optional, Union, Callable
import json
import pickle
import gzip
from pathlib import Path
import inspect
from functools import wraps
import warnings
import hashlib


# ============================================================================
# 时间处理工具
# ============================================================================


def create_time_series(
    start_time: Union[str, datetime],
    periods: int,
    freq: str = "H",
    tz: Optional[str] = None,
) -> pd.DatetimeIndex:
    """创建时间序列"""
    return pd.date_range(start=start_time, periods=periods, freq=freq, tz=tz)


def split_time_range(
    start_time: datetime, end_time: datetime, freq: str = "D"
) -> List[Tuple[datetime, datetime]]:
    """将时间范围按频率分割"""
    date_range = pd.date_range(start=start_time, end=end_time, freq=freq)
    intervals = []

    for i in range(len(date_range) - 1):
        intervals.append((date_range[i], date_range[i + 1]))

    return intervals


def is_weekend(date: datetime) -> bool:
    """判断是否为周末"""
    return date.weekday() >= 5


def is_holiday(date: datetime, holidays: List[datetime] = None) -> bool:
    """判断是否为节假日"""
    if holidays:
        return date in holidays
    return False


# ============================================================================
# 评估指标工具
# ============================================================================


def calculate_mape(y_true: np.ndarray, y_pred: np.ndarray) -> float:
    """计算MAPE（平均绝对百分比误差）"""
    mask = y_true != 0
    if np.sum(mask) == 0:
        return float("inf")

    y_true = y_true[mask]
    y_pred = y_pred[mask]

    return np.mean(np.abs((y_true - y_pred) / y_true)) * 100


def calculate_rmse(y_true: np.ndarray, y_pred: np.ndarray) -> float:
    """计算RMSE（均方根误差）"""
    return np.sqrt(np.mean((y_true - y_pred) ** 2))


def calculate_mae(y_true: np.ndarray, y_pred: np.ndarray) -> float:
    """计算MAE（平均绝对误差）"""
    return np.mean(np.abs(y_true - y_pred))


def calculate_r2(y_true: np.ndarray, y_pred: np.ndarray) -> float:
    """计算R²（决定系数）"""
    ss_res = np.sum((y_true - y_pred) ** 2)
    ss_tot = np.sum((y_true - np.mean(y_true)) ** 2)

    if ss_tot == 0:
        return 0.0

    return 1 - (ss_res / ss_tot)


def calculate_all_metrics(
    y_true: np.ndarray, y_pred: np.ndarray, metrics: List[str] = None
) -> Dict[str, float]:
    """计算所有评估指标"""
    if metrics is None:
        metrics = ["mape", "rmse", "mae", "r2"]

    results = {}
    metric_funcs = {
        "mape": calculate_mape,
        "rmse": calculate_rmse,
        "mae": calculate_mae,
        "r2": calculate_r2,
    }

    for metric in metrics:
        if metric in metric_funcs:
            results[metric] = metric_funcs[metric](y_true, y_pred)

    return results


# ============================================================================
# 数据处理工具
# ============================================================================


def format_results_to_df(
    timestamps: List[datetime],
    predictions: np.ndarray,
    actuals: Optional[np.ndarray] = None,
    lower_bounds: Optional[np.ndarray] = None,
    upper_bounds: Optional[np.ndarray] = None,
    metadata: Optional[Dict[str, Any]] = None,
) -> pd.DataFrame:
    """将结果格式化为DataFrame"""
    data = {"timestamp": timestamps, "prediction": predictions}

    if actuals is not None:
        data["actual"] = actuals

    if lower_bounds is not None and upper_bounds is not None:
        data["lower_bound"] = lower_bounds
        data["upper_bound"] = upper_bounds

    df = pd.DataFrame(data)

    # 添加元数据列
    if metadata:
        for key, value in metadata.items():
            if isinstance(value, (list, np.ndarray)) and len(value) == len(df):
                df[key] = value
            else:
                df[key] = value

    return df


def check_required_columns(
    df: pd.DataFrame, required_columns: List[str], data_type: str = "数据"
) -> List[str]:
    """检查必需列是否存在，返回缺失列列表"""
    missing_cols = [col for col in required_columns if col not in df.columns]
    return missing_cols


def validate_dataframe(
    df: pd.DataFrame,
    required_columns: List[str] = None,
    allow_nan: bool = True,
    min_rows: int = 1,
    max_rows: int = None,
) -> Dict[str, Any]:
    """验证DataFrame的有效性"""
    validation_results = {"is_valid": True, "errors": [], "warnings": [], "stats": {}}

    # 检查形状
    if len(df) < min_rows:
        validation_results["is_valid"] = False
        validation_results["errors"].append(
            f"行数不足，至少需要 {min_rows} 行，实际 {len(df)} 行"
        )

    if max_rows and len(df) > max_rows:
        validation_results["warnings"].append(
            f"行数超过建议值，建议不超过 {max_rows} 行，实际 {len(df)} 行"
        )

    # 检查必需列
    if required_columns:
        missing_cols = check_required_columns(df, required_columns)
        if missing_cols:
            validation_results["is_valid"] = False
            validation_results["errors"].append(f"缺失必需列: {missing_cols}")

    # 检查NaN值
    if not allow_nan:
        nan_columns = df.columns[df.isna().any()].tolist()
        if nan_columns:
            validation_results["is_valid"] = False
            validation_results["errors"].append(f"包含NaN值的列: {nan_columns}")

    # 统计信息
    validation_results["stats"] = {
        "rows": len(df),
        "columns": len(df.columns),
        "memory_usage": df.memory_usage(deep=True).sum(),
        "dtypes": df.dtypes.astype(str).to_dict(),
    }

    return validation_results


def normalize_data(
    data: np.ndarray,
    method: str = "minmax",
    feature_range: Tuple[float, float] = (0, 1),
) -> Tuple[np.ndarray, Dict[str, Any]]:
    """数据归一化"""
    if method == "minmax":
        min_val = np.min(data)
        max_val = np.max(data)

        if max_val - min_val == 0:
            # 所有值相同
            normalized = np.full_like(data, feature_range[0], dtype=float)
        else:
            normalized = (data - min_val) / (max_val - min_val)
            normalized = (
                normalized * (feature_range[1] - feature_range[0]) + feature_range[0]
            )

        scaler_info = {
            "method": method,
            "min": min_val,
            "max": max_val,
            "feature_range": feature_range,
        }

    elif method == "standard":
        mean_val = np.mean(data)
        std_val = np.std(data)

        if std_val == 0:
            normalized = np.zeros_like(data, dtype=float)
        else:
            normalized = (data - mean_val) / std_val

        scaler_info = {
            "method": method,
            "mean": mean_val,
            "std": std_val,
        }

    else:
        raise ValueError(f"不支持的归一化方法: {method}")

    return normalized, scaler_info


# ============================================================================
# 文件IO工具
# ============================================================================


def save_results(
    results: Dict[str, Any],
    file_path: str,
    format: str = "json",
    compress: bool = False,
) -> None:
    """保存结果到文件"""
    path = Path(file_path)
    path.parent.mkdir(exist_ok=True, parents=True)

    if format == "json":
        # 转换非序列化对象
        serializable_results = _make_serializable(results)

        if compress:
            with gzip.open(path.with_suffix(".json.gz"), "wt", encoding="utf-8") as f:
                json.dump(serializable_results, f, ensure_ascii=False, indent=2)
        else:
            with open(path, "w", encoding="utf-8") as f:
                json.dump(serializable_results, f, ensure_ascii=False, indent=2)

    elif format == "csv":
        if "df" in results:
            results["df"].to_csv(path, index=False)
    elif format == "pickle":
        with open(path, "wb") as f:
            pickle.dump(results, f)
    elif format == "parquet":
        if "df" in results:
            results["df"].to_parquet(path, index=False)
    else:
        raise ValueError(f"不支持的格式: {format}")


def load_results(file_path: str, format: str = "auto") -> Dict[str, Any]:
    """从文件加载结果"""
    path = Path(file_path)
    if not path.exists():
        raise FileNotFoundError(f"文件不存在: {file_path}")

    # 自动检测格式
    if format == "auto":
        if path.suffix in [".json", ".json.gz"]:
            format = "json"
        elif path.suffix == ".csv":
            format = "csv"
        elif path.suffix in [".pkl", ".pickle"]:
            format = "pickle"
        elif path.suffix == ".parquet":
            format = "parquet"
        else:
            format = "json"  # 默认

    if format == "json":
        if path.suffix == ".gz":
            with gzip.open(path, "rt", encoding="utf-8") as f:
                return json.load(f)
        else:
            with open(path, "r", encoding="utf-8") as f:
                return json.load(f)
    elif format == "csv":
        df = pd.read_csv(path)
        return {"df": df}
    elif format == "pickle":
        with open(path, "rb") as f:
            return pickle.load(f)
    elif format == "parquet":
        df = pd.read_parquet(path)
        return {"df": df}
    else:
        raise ValueError(f"不支持的格式: {format}")


def _make_serializable(obj: Any) -> Any:
    """将对象转换为可序列化格式"""
    if isinstance(obj, (np.ndarray, pd.Series)):
        return obj.tolist()
    elif isinstance(obj, pd.DataFrame):
        return obj.to_dict("records")
    elif isinstance(obj, (pd.Timestamp, datetime)):
        return obj.isoformat()
    elif isinstance(obj, (np.integer, np.floating)):
        return float(obj)
    elif isinstance(obj, dict):
        return {k: _make_serializable(v) for k, v in obj.items()}
    elif isinstance(obj, list):
        return [_make_serializable(item) for item in obj]
    elif isinstance(obj, (int, float, str, bool, type(None))):
        return obj
    else:
        # 尝试调用to_dict或to_json方法
        if hasattr(obj, "to_dict"):
            return obj.to_dict()
        elif hasattr(obj, "to_json"):
            return obj.to_json()
        else:
            return str(obj)


# ============================================================================
# 缓存工具
# ============================================================================


def memoize_with_ttl(ttl: int = 3600):
    """带TTL的缓存装饰器"""

    def decorator(func):
        cache = {}

        @wraps(func)
        def wrapper(*args, **kwargs):
            # 生成缓存键
            key = _generate_cache_key(func.__name__, args, kwargs)

            # 检查缓存
            if key in cache:
                value, timestamp = cache[key]
                if datetime.now().timestamp() - timestamp < ttl:
                    return value

            # 调用函数
            result = func(*args, **kwargs)

            # 更新缓存
            cache[key] = (result, datetime.now().timestamp())

            # 清理过期缓存
            _clean_expired_cache(cache, ttl)

            return result

        return wrapper

    return decorator


def _generate_cache_key(func_name: str, args: tuple, kwargs: dict) -> str:
    """生成缓存键"""
    key_parts = [func_name]

    # 处理args
    for arg in args:
        key_parts.append(str(arg))

    # 处理kwargs（按key排序）
    for k, v in sorted(kwargs.items()):
        key_parts.append(f"{k}={v}")

    # 使用hash确保键不会过长
    key_str = ":".join(key_parts)
    return hashlib.md5(key_str.encode()).hexdigest()


def _clean_expired_cache(cache: dict, ttl: int):
    """清理过期缓存"""
    current_time = datetime.now().timestamp()
    expired_keys = [
        key for key, (_, timestamp) in cache.items() if current_time - timestamp >= ttl
    ]

    for key in expired_keys:
        del cache[key]


# ============================================================================
# 装饰器和工具函数
# ============================================================================


def time_execution(func: Callable) -> Callable:
    """计时装饰器"""

    @wraps(func)
    def wrapper(*args, **kwargs):
        from .logger import get_logger

        logger = get_logger("performance")
        start_time = datetime.now()

        try:
            result = func(*args, **kwargs)
            duration = (datetime.now() - start_time).total_seconds()

            logger.log_performance(
                operation=func.__name__,
                duration=duration,
                args_count=len(args),
                kwargs_count=len(kwargs),
            )

            return result
        except Exception as e:
            duration = (datetime.now() - start_time).total_seconds()
            logger.error(f"{func.__name__} 执行失败，耗时: {duration:.4f}秒 - {str(e)}")
            raise

    return wrapper


def suppress_warnings(func: Callable) -> Callable:
    """抑制警告的装饰器"""

    @wraps(func)
    def wrapper(*args, **kwargs):
        with warnings.catch_warnings():
            warnings.simplefilter("ignore")
            return func(*args, **kwargs)

    return wrapper


def validate_arguments(func: Callable) -> Callable:
    """参数验证装饰器（基于类型注解）"""

    @wraps(func)
    def wrapper(*args, **kwargs):
        sig = inspect.signature(func)
        bound_args = sig.bind(*args, **kwargs)
        bound_args.apply_defaults()

        for name, value in bound_args.arguments.items():
            param = sig.parameters[name]

            # 检查类型注解
            if param.annotation != inspect.Parameter.empty:
                expected_type = param.annotation

                # 处理Optional类型
                if (
                    hasattr(expected_type, "__origin__")
                    and expected_type.__origin__ == Union
                ):
                    if type(None) in expected_type.__args__:
                        # 提取非None类型
                        non_none_types = [
                            t for t in expected_type.__args__ if t != type(None)
                        ]
                        if not non_none_types:
                            continue
                        expected_type = Union[tuple(non_none_types)]

                # 类型检查
                if not isinstance(value, expected_type):
                    raise TypeError(
                        f"参数 '{name}' 类型错误: "
                        f"期望 {expected_type}, 实际 {type(value)}"
                    )

        return func(*args, **kwargs)

    return wrapper


# ============================================================================
# 其他实用工具
# ============================================================================


def get_memory_usage(obj: Any) -> str:
    """获取对象内存使用量"""
    import sys

    if isinstance(obj, pd.DataFrame):
        memory_bytes = obj.memory_usage(deep=True).sum()
    elif isinstance(obj, pd.Series):
        memory_bytes = obj.memory_usage(deep=True)
    elif isinstance(obj, np.ndarray):
        memory_bytes = obj.nbytes
    else:
        memory_bytes = sys.getsizeof(obj)

    # 转换为合适单位
    for unit in ["B", "KB", "MB", "GB"]:
        if memory_bytes < 1024.0:
            return f"{memory_bytes:.2f} {unit}"
        memory_bytes /= 1024.0

    return f"{memory_bytes:.2f} TB"


def batch_generator(data: np.ndarray, batch_size: int):
    """批量生成器"""
    n_samples = len(data)

    for i in range(0, n_samples, batch_size):
        yield data[i : min(i + batch_size, n_samples)]


def set_random_seed(seed: int = 42):
    """设置随机种子（确保可重复性）"""
    import random

    random.seed(seed)
    np.random.seed(seed)

    # 如果安装了torch，也设置其种子
    try:
        import torch  # type: ignore

        torch.manual_seed(seed)
        if torch.cuda.is_available():
            torch.cuda.manual_seed_all(seed)
    except ImportError:
        pass

    # 如果安装了tensorflow，也设置其种子
    try:
        import tensorflow as tf  # type: ignore

        tf.random.set_seed(seed)
    except ImportError:
        pass


# ============================================================================
# 导出所有函数
# ============================================================================

__all__ = [
    # 时间处理
    "create_time_series",
    "split_time_range",
    "is_weekend",
    "is_holiday",
    # 评估指标
    "calculate_mape",
    "calculate_rmse",
    "calculate_mae",
    "calculate_r2",
    "calculate_all_metrics",
    # 数据处理
    "format_results_to_df",
    "check_required_columns",
    "validate_dataframe",
    "normalize_data",
    # 文件IO
    "save_results",
    "load_results",
    # 缓存工具
    "memoize_with_ttl",
    # 装饰器
    "time_execution",
    "suppress_warnings",
    "validate_arguments",
    # 其他工具
    "get_memory_usage",
    "batch_generator",
    "set_random_seed",
]
