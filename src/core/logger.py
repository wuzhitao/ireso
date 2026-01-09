import logging
import sys
import os
from pathlib import Path
from datetime import datetime
from typing import Optional, Dict, Any
from logging.handlers import RotatingFileHandler, TimedRotatingFileHandler


class CustomFormatter(logging.Formatter):
    """自定义日志格式器，支持颜色输出"""

    # 颜色代码
    COLORS = {
        "DEBUG": "\033[0;36m",  # 青色
        "INFO": "\033[0;32m",  # 绿色
        "WARNING": "\033[0;33m",  # 黄色
        "ERROR": "\033[0;31m",  # 红色
        "CRITICAL": "\033[1;31m",  # 粗体红色
    }
    RESET = "\033[0m"

    def format(self, record):
        """格式化日志记录"""
        # 添加调用者信息
        if record.levelno >= logging.WARNING:
            record.exc_info = record.exc_info or self._get_caller_info(record)

        # 调用父类格式化
        result = super().format(record)

        # 为控制台输出添加颜色
        if hasattr(record, "use_color") and record.use_color:
            color = self.COLORS.get(record.levelname, "")
            result = f"{color}{result}{self.RESET}"

        return result

    def _get_caller_info(self, record):
        """获取调用者信息"""
        import traceback

        try:
            stack = traceback.extract_stack()
            for frame in reversed(stack):
                if frame.filename != __file__ and not frame.filename.endswith(
                    "logging/__init__.py"
                ):
                    return None
        except:
            pass
        return None


def setup_logger(
    name: str = "源网荷储系统",
    log_dir: str = "./logs",
    level: str = "INFO",
    console_output: bool = True,
    enable_file_logging: bool = True,
    max_file_size: int = 10 * 1024 * 1024,  # 10MB
    backup_count: int = 10,
    enable_json_logging: bool = False,
    enable_performance_logging: bool = False,
) -> logging.Logger:
    """
    设置日志记录器

    Args:
        name: 日志器名称
        log_dir: 日志目录
        level: 日志级别 (DEBUG, INFO, WARNING, ERROR, CRITICAL)
        console_output: 是否输出到控制台
        enable_file_logging: 是否启用文件日志
        max_file_size: 单个日志文件最大大小（字节）
        backup_count: 备份文件数量
        enable_json_logging: 是否启用JSON格式日志
        enable_performance_logging: 是否启用性能日志

    Returns:
        logging.Logger: 配置好的日志记录器
    """
    # 日志级别转换
    log_level = getattr(logging, level.upper(), logging.INFO)

    # 创建日志目录
    log_path = Path(log_dir)
    log_path.mkdir(exist_ok=True, parents=True)

    # 创建日志记录器
    logger = logging.getLogger(name)
    logger.setLevel(log_level)

    # 避免重复添加handler
    if logger.handlers:
        # 更新现有logger的级别
        logger.setLevel(log_level)
        return logger

    # 标准格式器
    standard_formatter = CustomFormatter(
        "%(asctime)s - %(name)s - %(levelname)s - %(filename)s:%(lineno)d - %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S",
    )

    # JSON格式器（可选）
    if enable_json_logging:

        class JsonFormatter(logging.Formatter):
            def format(self, record):
                log_record = {
                    "timestamp": datetime.fromtimestamp(record.created).isoformat(),
                    "level": record.levelname,
                    "logger": record.name,
                    "file": record.filename,
                    "line": record.lineno,
                    "message": record.getMessage(),
                    "process": record.process,
                    "thread": record.threadName,
                }

                if record.exc_info:
                    log_record["exception"] = self.formatException(record.exc_info)

                if hasattr(record, "extra"):
                    log_record.update(record.extra)

                import json

                return json.dumps(log_record, ensure_ascii=False)

        json_formatter = JsonFormatter()

    # 1. 控制台处理器
    if console_output:
        console_handler = logging.StreamHandler(sys.stdout)
        console_handler.setLevel(log_level)
        console_handler.setFormatter(standard_formatter)
        # 添加颜色标记
        console_handler.addFilter(
            lambda record: setattr(record, "use_color", True) or True
        )
        logger.addHandler(console_handler)

    # 2. 文件处理器（按大小轮转）
    if enable_file_logging:
        # 主日志文件
        main_log_file = log_path / f"{name}.log"
        file_handler = RotatingFileHandler(
            main_log_file,
            maxBytes=max_file_size,
            backupCount=backup_count,
            encoding="utf-8",
        )
        file_handler.setLevel(log_level)
        file_handler.setFormatter(standard_formatter)
        logger.addHandler(file_handler)

        # 错误日志文件（单独）
        error_log_file = log_path / f"{name}_error.log"
        error_handler = RotatingFileHandler(
            error_log_file,
            maxBytes=max_file_size,
            backupCount=backup_count,
            encoding="utf-8",
        )
        error_handler.setLevel(logging.ERROR)
        error_handler.setFormatter(standard_formatter)
        logger.addHandler(error_handler)

        # JSON日志文件（可选）
        if enable_json_logging:
            json_log_file = log_path / f"{name}_json.log"
            json_handler = RotatingFileHandler(
                json_log_file,
                maxBytes=max_file_size,
                backupCount=backup_count,
                encoding="utf-8",
            )
            json_handler.setLevel(log_level)
            json_handler.setFormatter(json_formatter)
            logger.addHandler(json_handler)

    # 3. 性能日志处理器（可选）
    if enable_performance_logging:
        performance_log_file = log_path / f"{name}_performance.log"
        perf_handler = RotatingFileHandler(
            performance_log_file,
            maxBytes=max_file_size,
            backupCount=backup_count,
            encoding="utf-8",
        )
        perf_handler.setLevel(logging.INFO)
        perf_handler.setFormatter(
            CustomFormatter(
                "%(asctime)s - PERFORMANCE - %(message)s",
                datefmt="%Y-%m-%d %H:%M:%S",
            )
        )
        # 添加过滤器，只记录性能相关的日志
        perf_handler.addFilter(lambda record: hasattr(record, "perf") and record.perf)
        logger.addHandler(perf_handler)

    # 添加自定义方法
    def log_performance(self, operation: str, duration: float, **kwargs):
        """记录性能日志"""
        extra = {"perf": True, **kwargs}
        self.info(f"{operation} - 耗时: {duration:.4f}秒", extra=extra)

    def log_dataframe(self, df, name: str = "dataframe", sample_rows: int = 5):
        """记录DataFrame信息"""
        self.info(f"{name} 形状: {df.shape}")
        self.debug(f"{name} 列名: {list(df.columns)}")
        if sample_rows > 0 and len(df) > 0:
            sample = df.head(sample_rows).to_string()
            self.debug(f"{name} 样例数据:\n{sample}")

    # 将自定义方法添加到logger实例
    logger.log_performance = lambda op, dur, **kw: log_performance(
        logger, op, dur, **kw
    )
    logger.log_dataframe = lambda df, name="dataframe", sample=5: log_dataframe(
        logger, df, name, sample
    )

    return logger


def get_logger(name: str = None) -> logging.Logger:
    """
    获取日志记录器（如果没有则创建）

    Args:
        name: 日志器名称，如果为None则返回根日志器

    Returns:
        logging.Logger: 日志记录器
    """
    if name is None:
        return logging.getLogger()

    # 检查是否已存在
    logger = logging.getLogger(name)
    if not logger.handlers:
        # 如果没有handler，使用默认配置
        from .config import config_manager

        base_config = config_manager.get_base_config()

        logger = setup_logger(
            name=name,
            log_level=base_config.log_level,
            console_output=True,
            enable_file_logging=True,
        )

    return logger


class PerformanceTimer:
    """性能计时器上下文管理器"""

    def __init__(self, operation: str, logger: logging.Logger = None):
        self.operation = operation
        self.logger = logger or get_logger("performance")
        self.start_time = None

    def __enter__(self):
        self.start_time = datetime.now()
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        duration = (datetime.now() - self.start_time).total_seconds()
        if self.logger:
            self.logger.log_performance(self.operation, duration)
        return False  # 不处理异常


# 全局日志实例
logger = setup_logger()
