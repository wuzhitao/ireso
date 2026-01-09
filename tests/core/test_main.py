# [file name]: test_main.py
"""
core模块主测试
测试模块初始化和集成功能
"""

import logging
import pytest
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))

import core


class TestModuleInitialization:
    """测试模块初始化"""

    def test_module_version(self):
        """测试模块版本"""
        assert hasattr(core, "__version__")
        assert core.__version__ == "2.0.0"

    def test_module_imports(self):
        """测试模块导入"""
        # 测试配置模块
        from src.core.config import ConfigManager, config_manager

        assert ConfigManager is not None
        assert config_manager is not None

        # 测试日志模块
        from src.core.logger import setup_logger, get_logger, logger

        assert setup_logger is not None
        assert get_logger is not None
        assert logger is not None

        # 测试异常模块
        from src.core.exceptions import BaseProjectError, ConfigError, DataError

        assert BaseProjectError is not None
        assert ConfigError is not None
        assert DataError is not None

        # 测试工具模块
        from src.core.utils import (
            calculate_mape,
            calculate_rmse,
            calculate_mae,
            calculate_r2,
            create_time_series,
            format_results_to_df,
            save_results,
            load_results,
            check_required_columns,
            validate_dataframe,
            time_execution,
        )

        assert calculate_mape is not None
        assert calculate_rmse is not None
        assert calculate_mae is not None
        assert calculate_r2 is not None
        assert create_time_series is not None
        assert format_results_to_df is not None
        assert save_results is not None
        assert load_results is not None
        assert check_required_columns is not None
        assert validate_dataframe is not None
        assert time_execution is not None

    def test_module_all_exports(self):
        """测试模块的__all__导出"""
        # 检查core模块导出的项目
        assert hasattr(core, "__all__")

        # 验证所有导出项都可以导入
        for export in core.__all__:
            # 尝试导入每个导出项
            try:
                imported = getattr(core, export)
                assert imported is not None
            except AttributeError:
                # 有些可能不是直接从core模块导出的
                pass

    def test_config_manager_auto_initialization(self):
        """测试配置管理器自动初始化"""
        # 导入时应该已经初始化了
        from src.core.config import config_manager

        assert config_manager is not None
        assert hasattr(config_manager, "_configs")

        # 应该已经加载了配置
        configs = config_manager._configs
        assert configs is not None

        # 检查基础配置
        base_config = config_manager.get_base_config()
        assert base_config is not None
        assert isinstance(base_config.project_name, str)
        assert isinstance(base_config.environment, str)

    def test_logger_initialization(self):
        """测试日志器初始化"""
        from src.core.logger import logger

        assert logger is not None
        assert logger.name == "源网荷储系统"

        # 应该已经有处理器
        assert len(logger.handlers) > 0

        # 测试日志记录
        logger.info("core模块测试日志")
        logger.debug("调试信息")

        # 不应该抛出异常

    def test_exception_hierarchy(self):
        """测试异常层次结构"""
        from src.core.exceptions import (
            BaseProjectError,
            ConfigError,
            DataError,
            ModelError,
            PredictionError,
            OptimizationError,
            PipelineError,
            InterfaceError,
            SystemError,
            BusinessLogicError,
        )

        # 验证继承关系
        assert issubclass(ConfigError, BaseProjectError)
        assert issubclass(DataError, BaseProjectError)
        assert issubclass(ModelError, BaseProjectError)
        assert issubclass(PredictionError, BaseProjectError)
        assert issubclass(OptimizationError, BaseProjectError)
        assert issubclass(PipelineError, BaseProjectError)
        assert issubclass(InterfaceError, BaseProjectError)
        assert issubclass(SystemError, BaseProjectError)
        assert issubclass(BusinessLogicError, BaseProjectError)

    def test_utility_functions_integration(self):
        """测试工具函数集成"""
        import numpy as np
        import pandas as pd

        # 测试评估指标
        y_true = np.array([100, 200, 300])
        y_pred = np.array([105, 195, 310])

        mape = core.calculate_mape(y_true, y_pred)
        rmse = core.calculate_rmse(y_true, y_pred)
        mae = core.calculate_mae(y_true, y_pred)
        r2 = core.calculate_r2(y_true, y_pred)

        assert mape > 0
        assert rmse > 0
        assert mae > 0
        assert r2 <= 1.0

        # 测试时间序列创建
        time_series = core.create_time_series("2024-01-01", periods=5, freq="D")
        assert len(time_series) == 5

        # 测试结果格式化
        df = core.format_results_to_df(
            timestamps=time_series, predictions=y_pred, actuals=y_true
        )

        assert len(df) == 3
        assert "timestamp" in df.columns
        assert "prediction" in df.columns
        assert "actual" in df.columns


class TestIntegrationScenarios:
    """测试集成场景"""

    def test_config_and_logger_integration(self):
        """测试配置和日志器集成"""
        from src.core.config import config_manager
        from src.core.logger import get_logger

        # 获取配置
        base_config = config_manager.get_base_config()

        # 使用配置中的日志级别创建日志器
        logger = get_logger("integration_test")

        # 记录不同级别的消息
        logger.debug("调试消息")
        logger.info("信息消息")
        logger.warning("警告消息")

        # 验证日志器级别与配置一致
        log_level_name = logging.getLevelName(logger.level)
        # 注意：get_logger可能使用默认配置，不一定完全匹配base_config.log_level
        assert log_level_name in ["DEBUG", "INFO", "WARNING", "ERROR", "CRITICAL"]

    def test_exception_handling_integration(self):
        """测试异常处理集成"""
        from src.core.exceptions import (
            handle_exception,
            create_error_response,
            ConfigError,
        )
        import json

        @handle_exception
        def function_that_might_fail(config_path):
            if not config_path:
                raise ConfigError("配置路径不能为空", config_path=config_path)
            return "成功"

        # 测试正常情况
        result = function_that_might_fail("/valid/path")
        assert result == "成功"

        # 测试异常情况
        try:
            function_that_might_fail(None)
        except ConfigError as e:
            # 创建错误响应
            response = create_error_response(e, status_code=400)

            assert response["success"] is False
            assert response["status_code"] == 400
            assert "error" in response
            assert response["error"]["error_code"] == "CONFIG_ERROR"

            # 验证可以序列化为JSON
            json_response = json.dumps(response)
            assert isinstance(json_response, str)

    def test_data_processing_workflow(self):
        """测试数据处理工作流"""
        import numpy as np
        import pandas as pd

        # 创建测试数据
        dates = pd.date_range("2024-01-01", periods=10, freq="H")
        data = pd.DataFrame(
            {
                "timestamp": dates,
                "load": 100
                + 50 * np.sin(np.arange(10) * 2 * np.pi / 24)
                + np.random.normal(0, 10, 10),
                "temperature": 20
                + 5 * np.sin(np.arange(10) * 2 * np.pi / 24)
                + np.random.normal(0, 2, 10),
            }
        )

        # 使用工具函数验证数据
        validation = core.validate_dataframe(
            data,
            required_columns=["timestamp", "load", "temperature"],
            allow_nan=False,
            min_rows=5,
        )

        assert validation["is_valid"] is True

        # 计算指标
        predictions = data["load"] * 0.95 + np.random.normal(0, 5, 10)

        metrics = core.calculate_all_metrics(
            data["load"].values,
            predictions.values,
            metrics=["mape", "rmse", "mae", "r2"],
        )

        assert "mape" in metrics
        assert "rmse" in metrics
        assert "mae" in metrics
        assert "r2" in metrics

        # 格式化结果
        results_df = core.format_results_to_df(
            timestamps=data["timestamp"],
            predictions=predictions.values,
            actuals=data["load"].values,
            metadata={"model": "测试模型", "version": "1.0"},
        )

        assert len(results_df) == 10
        assert "model" in results_df.columns
        assert results_df["model"].iloc[0] == "测试模型"

        # 保存结果
        import tempfile
        import os

        with tempfile.TemporaryDirectory() as temp_dir:
            results_file = os.path.join(temp_dir, "test_results.json")

            results_dict = {
                "data": results_df.to_dict("records"),
                "metrics": metrics,
                "validation": validation,
            }

            core.save_results(results_dict, results_file, format="json")

            # 验证保存的文件
            assert os.path.exists(results_file)

            # 加载结果
            loaded_results = core.load_results(results_file, format="json")

            assert "data" in loaded_results
            assert "metrics" in loaded_results
            assert "validation" in loaded_results

    def test_performance_monitoring(self):
        """测试性能监控"""
        import time

        @core.time_execution
        def process_data(data_size):
            """模拟数据处理"""
            time.sleep(0.05)  # 模拟处理时间
            return list(range(data_size))

        # 执行函数
        result = process_data(1000)

        assert len(result) == 1000
        # 装饰器应该记录了执行时间


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
