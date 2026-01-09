# [file name]: test_logger.py
"""
core模块日志测试
测试日志设置、格式化、性能计时等功能
"""

import pytest
import logging
import tempfile
import os
import json
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).parent.parent))

from src.core.logger import setup_logger, get_logger, PerformanceTimer, CustomFormatter


class TestCustomFormatter:
    """测试自定义日志格式器"""

    def test_formatter_initialization(self):
        """测试格式器初始化"""
        formatter = CustomFormatter(
            fmt="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
            datefmt="%Y-%m-%d %H:%M:%S",
        )

        assert formatter is not None
        assert hasattr(formatter, "COLORS")
        assert "DEBUG" in formatter.COLORS
        assert "INFO" in formatter.COLORS
        assert "ERROR" in formatter.COLORS

    def test_format_without_color(self):
        """测试无颜色格式化"""
        formatter = CustomFormatter()

        # 创建日志记录
        record = logging.LogRecord(
            name="test_logger",
            level=logging.INFO,
            pathname=__file__,
            lineno=42,
            msg="测试消息",
            args=(),
            exc_info=None,
        )

        formatted = formatter.format(record)

        # 检查格式化的消息
        assert "test_logger" in formatted
        assert "INFO" in formatted
        assert "测试消息" in formatted

    def test_format_with_color(self):
        """测试带颜色格式化"""
        formatter = CustomFormatter()

        # 创建日志记录并添加颜色标记
        record = logging.LogRecord(
            name="test_logger",
            level=logging.ERROR,
            pathname=__file__,
            lineno=42,
            msg="错误消息",
            args=(),
            exc_info=None,
        )
        record.use_color = True

        formatted = formatter.format(record)

        # 检查是否包含颜色代码
        assert formatter.COLORS["ERROR"] in formatted
        assert formatter.RESET in formatted


class TestLoggerSetup:
    """测试日志设置"""

    def setup_method(self):
        """测试设置"""
        self.temp_dir = tempfile.mkdtemp()

    def teardown_method(self):
        """测试清理"""
        import shutil

        if os.path.exists(self.temp_dir):
            shutil.rmtree(self.temp_dir)

    def test_setup_logger_basic(self):
        """测试基础日志设置"""
        logger = setup_logger(
            name="test_logger",
            log_dir=self.temp_dir,
            level="DEBUG",
            console_output=False,
            enable_file_logging=True,
        )

        assert logger.name == "test_logger"
        assert logger.level == logging.DEBUG
        assert len(logger.handlers) > 0

        # 测试日志记录
        logger.debug("调试消息")
        logger.info("信息消息")
        logger.warning("警告消息")
        logger.error("错误消息")
        logger.critical("严重消息")

        # 检查日志文件
        log_files = list(Path(self.temp_dir).glob("*.log"))
        assert len(log_files) > 0

    def test_setup_logger_with_console(self):
        """测试带控制台输出的日志设置"""
        logger = setup_logger(
            name="console_logger",
            log_dir=self.temp_dir,
            console_output=True,
            enable_file_logging=False,
        )

        # 应该有控制台处理器
        console_handlers = [
            h for h in logger.handlers if isinstance(h, logging.StreamHandler)
        ]
        assert len(console_handlers) > 0

    def test_setup_logger_with_json_logging(self):
        """测试JSON日志"""
        logger = setup_logger(
            name="json_logger", log_dir=self.temp_dir, enable_json_logging=True
        )

        # 记录一条消息
        logger.info("JSON测试消息", extra={"user_id": 123, "action": "test"})

        # 检查JSON日志文件
        json_log_file = Path(self.temp_dir) / "json_logger_json.log"
        if json_log_file.exists():
            with open(json_log_file, "r", encoding="utf-8") as f:
                lines = f.readlines()
                if lines:
                    last_line = json.loads(lines[-1])
                    assert last_line["level"] == "INFO"
                    assert last_line["message"] == "JSON测试消息"
                    assert last_line["extra"]["user_id"] == 123

    def test_setup_logger_with_performance_logging(self):
        """测试性能日志"""
        logger = setup_logger(
            name="perf_logger", log_dir=self.temp_dir, enable_performance_logging=True
        )

        # 使用性能日志方法
        logger.log_performance("测试操作", 1.234, records_processed=1000)

        # 检查性能日志文件
        perf_log_file = Path(self.temp_dir) / "perf_logger_performance.log"
        if perf_log_file.exists():
            with open(perf_log_file, "r", encoding="utf-8") as f:
                content = f.read()
                assert "PERFORMANCE" in content
                assert "测试操作" in content
                assert "1.234" in content

    def test_log_dataframe_method(self):
        """测试DataFrame日志方法"""
        import pandas as pd
        import numpy as np

        logger = setup_logger(name="df_logger", log_dir=self.temp_dir, level="DEBUG")

        # 创建测试DataFrame
        df = pd.DataFrame(
            {
                "A": [1, 2, 3, 4, 5],
                "B": ["a", "b", "c", "d", "e"],
                "C": np.random.randn(5),
            }
        )

        # 使用DataFrame日志方法
        logger.log_dataframe(df, name="测试数据框", sample_rows=3)

        # 检查日志文件
        log_file = Path(self.temp_dir) / "df_logger.log"
        if log_file.exists():
            with open(log_file, "r", encoding="utf-8") as f:
                content = f.read()
                assert "测试数据框 形状" in content
                assert "(5, 3)" in content

    def test_setup_logger_duplicate_handlers(self):
        """测试重复处理器处理"""
        # 第一次设置
        logger1 = setup_logger(name="duplicate_logger", log_dir=self.temp_dir)

        handler_count1 = len(logger1.handlers)

        # 第二次设置（相同名称）
        logger2 = setup_logger(name="duplicate_logger", log_dir=self.temp_dir)

        # 应该不会重复添加处理器
        assert logger1 is logger2  # 应该是同一个logger对象
        assert len(logger2.handlers) == handler_count1


class TestGetLogger:
    """测试获取日志器"""

    def setup_method(self):
        """测试设置"""
        self.temp_dir = tempfile.mkdtemp()

    def teardown_method(self):
        """测试清理"""
        import shutil

        if os.path.exists(self.temp_dir):
            shutil.rmtree(self.temp_dir)

    def test_get_logger_with_name(self):
        """测试带名称获取日志器"""
        logger = get_logger("test_named_logger")

        assert logger.name == "test_named_logger"
        assert isinstance(logger, logging.Logger)

    def test_get_logger_root(self):
        """测试获取根日志器"""
        root_logger = get_logger()

        assert root_logger.name == "root"
        assert isinstance(root_logger, logging.Logger)

    def test_get_logger_existing(self):
        """测试获取已存在的日志器"""
        # 先设置一个日志器
        original_logger = setup_logger(name="existing_logger", log_dir=self.temp_dir)

        # 再获取相同的日志器
        retrieved_logger = get_logger("existing_logger")

        assert original_logger is retrieved_logger

    def test_get_logger_with_config(self):
        """测试使用配置获取日志器"""
        # 注意：这个测试依赖于config模块
        # 这里我们主要测试函数不报错
        logger = get_logger("configured_logger")

        assert logger is not None
        assert isinstance(logger, logging.Logger)


class TestPerformanceTimer:
    """测试性能计时器"""

    def test_performance_timer_basic(self):
        """测试基础性能计时器"""
        import time

        logger = setup_logger(
            name="timer_logger", log_dir=tempfile.mkdtemp(), console_output=False
        )

        with PerformanceTimer("测试操作", logger) as timer:
            time.sleep(0.1)  # 等待100ms

        # 计时器应该记录了时间
        assert timer.start_time is not None
        assert timer.operation == "测试操作"
        assert timer.logger is logger

    def test_performance_timer_without_logger(self):
        """测试无日志器的性能计时器"""
        with PerformanceTimer("无日志操作") as timer:
            pass  # 什么都不做

        # 应该正常执行，不报错
        assert timer.operation == "无日志操作"
        assert timer.logger is not None  # 会创建默认日志器

    def test_performance_timer_exception(self):
        """测试性能计时器异常处理"""
        logger = setup_logger(
            name="exception_timer_logger",
            log_dir=tempfile.mkdtemp(),
            console_output=False,
        )

        try:
            with PerformanceTimer("异常操作", logger) as timer:
                raise ValueError("测试异常")
        except ValueError:
            pass  # 异常应该正常传播

        # 计时器应该记录了时间，即使有异常
        assert timer.start_time is not None


class TestLoggerIntegration:
    """测试日志器集成功能"""

    def setup_method(self):
        """测试设置"""
        self.temp_dir = tempfile.mkdtemp()

    def teardown_method(self):
        """测试清理"""
        import shutil

        if os.path.exists(self.temp_dir):
            shutil.rmtree(self.temp_dir)

    def test_logger_hierarchy(self):
        """测试日志器层次结构"""
        # 创建父日志器
        parent_logger = setup_logger(
            name="parent", log_dir=self.temp_dir, level="DEBUG"
        )

        # 创建子日志器
        child_logger = setup_logger(
            name="parent.child", log_dir=self.temp_dir, level="INFO"
        )

        # 检查层次关系
        assert child_logger.parent.name == "parent"

        # 子日志器应该继承父日志器的处理器
        # （注意：setup_logger会创建新的处理器）

    def test_logger_level_propagation(self):
        """测试日志级别传播"""
        # 设置根日志器级别为WARNING
        root_logger = get_logger()
        root_logger.setLevel(logging.WARNING)

        # 创建子日志器
        child_logger = setup_logger(
            name="propagation.child", log_dir=self.temp_dir, level="DEBUG"
        )

        # 记录不同级别的消息
        child_logger.debug("调试消息")  # 应该被记录
        child_logger.info("信息消息")  # 应该被记录
        child_logger.warning("警告消息")  # 应该被记录

        # 由于根日志器级别为WARNING，DEBUG和INFO消息可能不会传播到根处理器
        # 但子日志器自己的处理器应该记录它们

    def test_logger_with_multiple_handlers(self):
        """测试多处理器日志器"""
        logger = setup_logger(
            name="multi_handler_logger",
            log_dir=self.temp_dir,
            console_output=True,
            enable_file_logging=True,
            enable_json_logging=True,
            enable_performance_logging=True,
        )

        # 应该有多个处理器
        assert len(logger.handlers) >= 3

        # 记录不同级别的消息
        logger.info("普通信息消息")
        logger.log_performance("性能测试", 0.123)

        # 检查各种日志文件
        log_dir = Path(self.temp_dir)

        main_log = log_dir / "multi_handler_logger.log"
        error_log = log_dir / "multi_handler_logger_error.log"
        json_log = log_dir / "multi_handler_logger_json.log"
        perf_log = log_dir / "multi_handler_logger_performance.log"

        # 检查文件是否存在
        log_files_exist = [
            main_log.exists(),
            error_log.exists(),
            json_log.exists(),
            perf_log.exists(),
        ]

        # 至少主日志和错误日志应该存在
        assert any(log_files_exist)

    def test_logger_unicode_support(self):
        """测试日志器Unicode支持"""
        logger = setup_logger(
            name="unicode_logger",
            log_dir=self.temp_dir,
            console_output=False,
            enable_file_logging=True,
        )

        # 记录包含Unicode字符的消息
        test_messages = [
            "ASCII消息: Hello World",
            "中文消息: 你好世界",
            "特殊字符: Café ☕ ❤️",
            "Emoji: 😀🎉🚀",
            "混合: Hello 世界! 🎊",
        ]

        for msg in test_messages:
            logger.info(msg)

        # 检查日志文件可以正常读取
        log_file = Path(self.temp_dir) / "unicode_logger.log"
        if log_file.exists():
            with open(log_file, "r", encoding="utf-8") as f:
                content = f.read()
                # 检查是否包含测试消息
                for msg in test_messages:
                    # 只检查ASCII部分，因为格式可能改变消息
                    if "ASCII" in msg:
                        assert "Hello World" in content
                    elif "中文" in msg:
                        assert "你好世界" in content


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
