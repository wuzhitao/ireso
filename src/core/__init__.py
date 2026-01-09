# src/core/__init__.py
"""
核心模块
提供项目的基础设施和工具
"""

from .config import ConfigManager, ConfigError
from .logger import get_logger, setup_logging
from .exceptions import BaseProjectError
from .utils import time_execution, save_object, load_object
from .factory import (
    create_predictor,
    register_predictor,
    register_predictor_module,
    get_available_predictors,
    get_predictor_info,
    create_linear_regression,
    create_random_forest,
    create_xgboost,
    create_lstm,
    FactoryError,
    ModelNotFoundError,
    ModelRegistrationError,
)

__all__ = [
    # 配置管理
    "ConfigManager",
    "ConfigError",
    # 日志管理
    "get_logger",
    "setup_logging",
    # 异常处理
    "BaseProjectError",
    # 工具函数
    "time_execution",
    "save_object",
    "load_object",
    # 工厂模块
    "create_predictor",
    "register_predictor",
    "register_predictor_module",
    "get_available_predictors",
    "get_predictor_info",
    "create_linear_regression",
    "create_random_forest",
    "create_xgboost",
    "create_lstm",
    "FactoryError",
    "ModelNotFoundError",
    "ModelRegistrationError",
]
