# [file name]: test_config.py
"""
core模块配置测试
测试ConfigManager、ForecastConfig、OptimizationConfig、BaseConfig
"""

import pytest
import yaml
import json
import tempfile
import os
from pathlib import Path
from datetime import datetime
import sys

sys.path.insert(0, str(Path(__file__).parent.parent))

from src.core.config import (
    ForecastConfig,
    OptimizationConfig,
    BaseConfig,
    ConfigManager,
    config_manager,
    ConfigParseError,
    ConfigValidationError,
)


class TestForecastConfig:
    """测试预测配置"""

    def test_default_values(self):
        """测试默认值"""
        config = ForecastConfig()

        assert config.models == []
        assert config.train_test_split == 0.8
        assert config.mape_threshold == 10.0
        assert config.n_clusters == 3
        assert config.forecast_horizon == 24
        assert config.confidence_level == 0.95

    def test_custom_values(self):
        """测试自定义值"""
        config = ForecastConfig(
            models=["lstm", "prophet"],
            train_test_split=0.7,
            mape_threshold=5.0,
            n_clusters=5,
            forecast_horizon=48,
            confidence_level=0.99,
        )

        assert config.models == ["lstm", "prophet"]
        assert config.train_test_split == 0.7
        assert config.mape_threshold == 5.0
        assert config.n_clusters == 5
        assert config.forecast_horizon == 48
        assert config.confidence_level == 0.99

    def test_validation_success(self):
        """测试验证成功"""
        config = ForecastConfig(
            train_test_split=0.8,
            mape_threshold=10.0,
            n_clusters=3,
            forecast_horizon=24,
            confidence_level=0.95,
        )

        errors = config.validate()
        assert len(errors) == 0

    def test_validation_train_test_split_invalid(self):
        """测试训练集比例验证"""
        config = ForecastConfig(train_test_split=1.5)
        errors = config.validate()

        assert len(errors) == 1
        assert "train_test_split" in errors[0]
        assert "0.1到0.9之间" in errors[0]

    def test_validation_mape_threshold_invalid(self):
        """测试MAPE阈值验证"""
        config = ForecastConfig(mape_threshold=-5.0)
        errors = config.validate()

        assert len(errors) == 1
        assert "mape_threshold" in errors[0]
        assert "必须大于0" in errors[0]

    def test_validation_n_clusters_invalid(self):
        """测试聚类数量验证"""
        config = ForecastConfig(n_clusters=0)
        errors = config.validate()

        assert len(errors) == 1
        assert "n_clusters" in errors[0]
        assert "大于等于1" in errors[0]

    def test_validation_forecast_horizon_invalid(self):
        """测试预测范围验证"""
        config = ForecastConfig(forecast_horizon=0)
        errors = config.validate()

        assert len(errors) == 1
        assert "forecast_horizon" in errors[0]
        assert "大于等于1" in errors[0]

    def test_validation_confidence_level_invalid(self):
        """测试置信度验证"""
        config = ForecastConfig(confidence_level=0.3)
        errors = config.validate()

        assert len(errors) == 1
        assert "confidence_level" in errors[0]
        assert "0.5到0.99之间" in errors[0]

    def test_validation_multiple_errors(self):
        """测试多个验证错误"""
        config = ForecastConfig(
            train_test_split=1.5,
            mape_threshold=-5.0,
            n_clusters=0,
            forecast_horizon=0,
            confidence_level=0.3,
        )

        errors = config.validate()
        assert len(errors) == 5


class TestOptimizationConfig:
    """测试优化配置"""

    def test_default_values(self):
        """测试默认值"""
        config = OptimizationConfig()

        assert config.storage_capacity == 1000.0
        assert config.storage_power == 500.0
        assert config.min_soc == 0.1
        assert config.max_soc == 0.9
        assert config.efficiency == 0.95
        assert config.initial_soc == 0.5
        assert config.max_purchase_power == 1000.0
        assert config.solver_time_limit == 300
        assert config.energy_prices == {}

    def test_custom_values(self):
        """测试自定义值"""
        energy_prices = {"peak": 1.5, "off_peak": 0.8, "shoulder": 1.2}

        config = OptimizationConfig(
            storage_capacity=2000.0,
            storage_power=800.0,
            min_soc=0.2,
            max_soc=0.95,
            efficiency=0.9,
            initial_soc=0.6,
            max_purchase_power=1500.0,
            solver_time_limit=600,
            energy_prices=energy_prices,
        )

        assert config.storage_capacity == 2000.0
        assert config.storage_power == 800.0
        assert config.min_soc == 0.2
        assert config.max_soc == 0.95
        assert config.efficiency == 0.9
        assert config.initial_soc == 0.6
        assert config.max_purchase_power == 1500.0
        assert config.solver_time_limit == 600
        assert config.energy_prices == energy_prices

    def test_validation_success(self):
        """测试验证成功"""
        config = OptimizationConfig()
        errors = config.validate()

        assert len(errors) == 0

    def test_validation_storage_capacity_invalid(self):
        """测试储能容量验证"""
        config = OptimizationConfig(storage_capacity=0)
        errors = config.validate()

        assert len(errors) == 1
        assert "storage_capacity" in errors[0]
        assert "必须大于0" in errors[0]

    def test_validation_storage_power_invalid(self):
        """测试储能功率验证"""
        config = OptimizationConfig(storage_power=-100)
        errors = config.validate()

        assert len(errors) == 1
        assert "storage_power" in errors[0]
        assert "必须大于0" in errors[0]

    def test_validation_soc_invalid(self):
        """测试SOC验证"""
        # 测试最小值超出范围
        config = OptimizationConfig(min_soc=-0.1)
        errors = config.validate()

        assert len(errors) == 1
        assert "min_soc" in errors[0]
        assert "0到1之间" in errors[0]

        # 测试最大值超出范围
        config = OptimizationConfig(max_soc=1.5)
        errors = config.validate()

        assert len(errors) == 1
        assert "max_soc" in errors[0]
        assert "0到1之间" in errors[0]

    def test_validation_min_soc_greater_than_max(self):
        """测试最小SOC大于最大SOC"""
        config = OptimizationConfig(min_soc=0.8, max_soc=0.5)
        errors = config.validate()

        assert len(errors) == 1
        assert "min_soc必须小于max_soc" in errors[0]

    def test_validation_efficiency_invalid(self):
        """测试效率验证"""
        config = OptimizationConfig(efficiency=1.5)
        errors = config.validate()

        assert len(errors) == 1
        assert "efficiency" in errors[0]
        assert "0到1之间" in errors[0]

    def test_validation_initial_soc_invalid(self):
        """测试初始SOC验证"""
        config = OptimizationConfig(initial_soc=1.5)
        errors = config.validate()

        assert len(errors) == 1
        assert "initial_soc" in errors[0]
        assert "0到1之间" in errors[0]

    def test_validation_max_purchase_power_invalid(self):
        """测试最大购电功率验证"""
        config = OptimizationConfig(max_purchase_power=0)
        errors = config.validate()

        assert len(errors) == 1
        assert "max_purchase_power" in errors[0]
        assert "必须大于0" in errors[0]

    def test_validation_solver_time_limit_invalid(self):
        """测试求解器时间限制验证"""
        config = OptimizationConfig(solver_time_limit=0)
        errors = config.validate()

        assert len(errors) == 1
        assert "solver_time_limit" in errors[0]
        assert "大于等于1" in errors[0]


class TestBaseConfig:
    """测试基础配置"""

    def test_default_values(self):
        """测试默认值"""
        config = BaseConfig()

        assert config.project_name == "源网荷储系统"
        assert config.environment == "development"
        assert config.log_level == "INFO"
        assert config.data_dir == "./data"
        assert config.results_dir == "./results"
        assert config.cache_dir == "./cache"
        assert config.enable_cache is True
        assert config.cache_ttl == 3600

    def test_custom_values(self):
        """测试自定义值"""
        config = BaseConfig(
            project_name="测试项目",
            environment="production",
            log_level="DEBUG",
            data_dir="/custom/data",
            results_dir="/custom/results",
            cache_dir="/custom/cache",
            enable_cache=False,
            cache_ttl=7200,
        )

        assert config.project_name == "测试项目"
        assert config.environment == "production"
        assert config.log_level == "DEBUG"
        assert config.data_dir == "/custom/data"
        assert config.results_dir == "/custom/results"
        assert config.cache_dir == "/custom/cache"
        assert config.enable_cache is False
        assert config.cache_ttl == 7200

    def test_validation_success(self):
        """测试验证成功"""
        config = BaseConfig()
        errors = config.validate()

        assert len(errors) == 0

    def test_validation_environment_invalid(self):
        """测试环境验证"""
        config = BaseConfig(environment="invalid_env")
        errors = config.validate()

        assert len(errors) == 1
        assert "environment" in errors[0]
        assert "必须是" in errors[0]

    def test_validation_log_level_invalid(self):
        """测试日志级别验证"""
        config = BaseConfig(log_level="INVALID")
        errors = config.validate()

        assert len(errors) == 1
        assert "log_level" in errors[0]
        assert "必须是" in errors[0]


class TestConfigManager:
    """测试配置管理器"""

    def setup_method(self):
        """测试设置"""
        self.temp_dir = tempfile.mkdtemp()
        self.config_dir = Path(self.temp_dir) / "config"
        self.config_dir.mkdir()

        # 创建默认配置文件
        self.create_test_configs()

    def teardown_method(self):
        """测试清理"""
        import shutil

        if os.path.exists(self.temp_dir):
            shutil.rmtree(self.temp_dir)

    def create_test_configs(self):
        """创建测试配置文件"""
        # base.yaml
        base_config = {
            "project_name": "测试项目",
            "environment": "testing",
            "log_level": "DEBUG",
            "data_dir": "./test_data",
            "results_dir": "./test_results",
            "cache_dir": "./test_cache",
            "enable_cache": True,
            "cache_ttl": 1800,
        }

        with open(self.config_dir / "base.yaml", "w", encoding="utf-8") as f:
            yaml.dump(base_config, f, allow_unicode=True)

        # forecasting.yaml
        forecasting_config = {
            "models": ["arima", "prophet"],
            "training": {
                "train_test_split": 0.75,
                "cross_validation": True,
                "cv_folds": 3,
            },
            "validation": {"mape_threshold": 8.0, "enable_early_stopping": True},
            "clustering": {"n_clusters": 4, "method": "kmeans"},
            "forecast": {"horizon": 36, "confidence_level": 0.9},
        }

        with open(self.config_dir / "forecasting.yaml", "w", encoding="utf-8") as f:
            yaml.dump(forecasting_config, f, allow_unicode=True)

        # optimization.yaml
        optimization_config = {
            "storage": {
                "capacity_kwh": 1500.0,
                "power_kw": 600.0,
                "min_soc": 0.15,
                "max_soc": 0.92,
                "efficiency_charge": 0.93,
                "efficiency_discharge": 0.93,
                "initial_soc": 0.55,
            },
            "grid": {
                "max_purchase_power": 1200.0,
                "price_scheme": "time_of_use",
                "energy_prices": {"peak": 1.3, "off_peak": 0.7, "shoulder": 0.9},
            },
            "solver": {"name": "gurobi", "time_limit_seconds": 600, "mip_gap": 0.02},
        }

        with open(self.config_dir / "optimization.yaml", "w", encoding="utf-8") as f:
            yaml.dump(optimization_config, f, allow_unicode=True)

    def test_config_manager_initialization(self):
        """测试配置管理器初始化"""
        manager = ConfigManager(config_dir=str(self.config_dir))

        assert manager.config_dir == self.config_dir
        assert "_configs" in manager.__dict__
        assert "_loaded_time" in manager.__dict__
        assert "_default_configs" in manager.__dict__

        # 检查默认配置
        default_configs = manager._default_configs
        assert "base" in default_configs
        assert "forecasting" in default_configs
        assert "optimization" in default_configs

    def test_load_all_configs(self):
        """测试加载所有配置"""
        manager = ConfigManager(config_dir=str(self.config_dir))
        manager.load_all_configs(use_env_vars=False)

        # 检查配置是否加载
        assert "base" in manager._configs
        assert "forecasting" in manager._configs
        assert "optimization" in manager._configs

        # 检查加载时间
        assert "base" in manager._loaded_time
        assert isinstance(manager._loaded_time["base"], datetime)

        # 检查配置值（应该合并了文件配置和默认配置）
        base_config = manager._configs["base"]
        assert base_config["project_name"] == "测试项目"  # 来自文件
        assert base_config["enable_cache"] is True  # 来自文件
        assert "cache_ttl" in base_config  # 来自默认配置

    def test_get_method(self):
        """测试get方法"""
        manager = ConfigManager(config_dir=str(self.config_dir))
        manager.load_all_configs()

        # 测试点号分隔的键路径
        value = manager.get("forecasting.training.train_test_split")
        assert value == 0.75

        value = manager.get("forecasting.forecast.horizon")
        assert value == 36

        value = manager.get("optimization.storage.capacity_kwh")
        assert value == 1500.0

        # 测试不存在的键
        value = manager.get("nonexistent.key", default="default_value")
        assert value == "default_value"

        value = manager.get("forecasting.nonexistent", default=None)
        assert value is None

    def test_set_method(self):
        """测试set方法"""
        manager = ConfigManager(config_dir=str(self.config_dir))
        manager.load_all_configs()

        # 设置新值
        manager.set("custom.key", "custom_value")
        assert manager.get("custom.key") == "custom_value"

        # 更新现有值
        manager.set("forecasting.training.train_test_split", 0.85)
        assert manager.get("forecasting.training.train_test_split") == 0.85

        # 设置嵌套值
        manager.set("new.nested.key", 42)
        assert manager.get("new.nested.key") == 42

    def test_get_base_config(self):
        """测试获取基础配置对象"""
        manager = ConfigManager(config_dir=str(self.config_dir))
        manager.load_all_configs()

        base_config = manager.get_base_config()

        assert isinstance(base_config, BaseConfig)
        assert base_config.project_name == "测试项目"
        assert base_config.environment == "testing"
        assert base_config.log_level == "DEBUG"
        assert base_config.data_dir == "./test_data"

    def test_get_forecast_config(self):
        """测试获取预测配置对象"""
        manager = ConfigManager(config_dir=str(self.config_dir))
        manager.load_all_configs()

        forecast_config = manager.get_forecast_config()

        assert isinstance(forecast_config, ForecastConfig)
        assert forecast_config.models == ["arima", "prophet"]
        assert forecast_config.train_test_split == 0.75
        assert forecast_config.mape_threshold == 8.0
        assert forecast_config.n_clusters == 4
        assert forecast_config.forecast_horizon == 36
        assert forecast_config.confidence_level == 0.9

    def test_get_optimization_config(self):
        """测试获取优化配置对象"""
        manager = ConfigManager(config_dir=str(self.config_dir))
        manager.load_all_configs()

        optimization_config = manager.get_optimization_config()

        assert isinstance(optimization_config, OptimizationConfig)
        assert optimization_config.storage_capacity == 1500.0
        assert optimization_config.storage_power == 600.0
        assert optimization_config.min_soc == 0.15
        assert optimization_config.max_soc == 0.92
        assert optimization_config.efficiency == 0.93
        assert optimization_config.initial_soc == 0.55
        assert optimization_config.max_purchase_power == 1200.0
        assert optimization_config.solver_time_limit == 600
        assert "peak" in optimization_config.energy_prices

    def test_to_dict(self):
        """测试转换为字典"""
        manager = ConfigManager(config_dir=str(self.config_dir))
        manager.load_all_configs()

        config_dict = manager.to_dict()

        assert isinstance(config_dict, dict)
        assert "base" in config_dict
        assert "forecasting" in config_dict
        assert "optimization" in config_dict

        # 检查转换后的值
        assert config_dict["base"]["project_name"] == "测试项目"
        assert config_dict["forecasting"]["training"]["train_test_split"] == 0.75

    def test_save_config(self):
        """测试保存配置"""
        manager = ConfigManager(config_dir=str(self.config_dir))
        manager.load_all_configs()

        # 修改配置
        manager.set("base.project_name", "修改后的项目")

        # 保存到新文件
        save_dir = Path(self.temp_dir) / "save_test"
        save_dir.mkdir()

        manager.save("base", str(save_dir / "base_saved.yaml"))

        # 验证保存的文件
        saved_file = save_dir / "base_saved.yaml"
        assert saved_file.exists()

        with open(saved_file, "r", encoding="utf-8") as f:
            saved_config = yaml.safe_load(f)

        assert saved_config["project_name"] == "修改后的项目"

    def test_dump_json(self):
        """测试导出JSON"""
        manager = ConfigManager(config_dir=str(self.config_dir))
        manager.load_all_configs()

        json_str = manager.dump_json()

        assert isinstance(json_str, str)

        # 验证JSON可以解析
        json_data = json.loads(json_str)
        assert "base" in json_data
        assert "forecasting" in json_data

    def test_missing_config_file(self):
        """测试缺少配置文件"""
        # 删除一个配置文件
        os.remove(self.config_dir / "forecasting.yaml")

        manager = ConfigManager(config_dir=str(self.config_dir))

        # 应该能正常加载，使用默认配置
        manager.load_all_configs()

        assert "forecasting" in manager._configs
        # 使用默认配置的模型列表
        forecast_config = manager.get_forecast_config()
        assert forecast_config.models == ["arima", "prophet", "lstm"]  # 来自默认配置

    def test_invalid_config_file(self):
        """测试无效的配置文件"""
        # 创建无效的YAML文件
        with open(self.config_dir / "invalid.yaml", "w", encoding="utf-8") as f:
            f.write("invalid: yaml: : :")

        manager = ConfigManager(config_dir=str(self.config_dir))

        # 应该抛出异常
        with pytest.raises(ConfigParseError):
            manager.load_all_configs()

    def test_reload_if_changed(self):
        """测试配置文件变化时重新加载"""
        manager = ConfigManager(config_dir=str(self.config_dir))
        manager.load_all_configs()

        # 修改配置文件
        with open(self.config_dir / "base.yaml", "r", encoding="utf-8") as f:
            base_config = yaml.safe_load(f)

        base_config["project_name"] = "重新加载的项目"

        with open(self.config_dir / "base.yaml", "w", encoding="utf-8") as f:
            yaml.dump(base_config, f, allow_unicode=True)

        # 等待一下，确保文件修改时间不同
        import time

        time.sleep(0.1)

        # 重新加载
        reloaded = manager.reload_if_changed()

        assert reloaded is True
        assert manager.get("base.project_name") == "重新加载的项目"

    def test_environment_variables_override(self):
        """测试环境变量覆盖"""
        import os

        # 设置环境变量
        os.environ["APP_BASE_PROJECT_NAME"] = "环境变量项目"
        os.environ["APP_BASE_LOG_LEVEL"] = "WARNING"
        os.environ["APP_FORECASTING_TRAINING_TRAIN_TEST_SPLIT"] = "0.65"

        try:
            manager = ConfigManager(config_dir=str(self.config_dir))
            manager.load_all_configs(use_env_vars=True)

            # 环境变量应该覆盖文件配置
            assert manager.get("base.project_name") == "环境变量项目"
            assert manager.get("base.log_level") == "WARNING"
            assert manager.get("forecasting.training.train_test_split") == 0.65

        finally:
            # 清理环境变量
            del os.environ["APP_BASE_PROJECT_NAME"]
            del os.environ["APP_BASE_LOG_LEVEL"]
            del os.environ["APP_FORECASTING_TRAINING_TRAIN_TEST_SPLIT"]

    def test_validation_error(self):
        """测试配置验证错误"""
        # 创建无效配置
        invalid_config = {
            "forecasting": {"training": {"train_test_split": 1.5}}  # 无效值
        }

        # 写入文件
        invalid_file = self.config_dir / "invalid_forecasting.yaml"
        with open(invalid_file, "w", encoding="utf-8") as f:
            yaml.dump(invalid_config, f, allow_unicode=True)

        manager = ConfigManager(config_dir=str(self.config_dir))

        # 重命名文件以替换原来的forecasting配置
        os.rename(
            self.config_dir / "forecasting.yaml",
            self.config_dir / "forecasting_backup.yaml",
        )
        os.rename(invalid_file, self.config_dir / "forecasting.yaml")

        try:
            # 应该抛出验证错误
            with pytest.raises(ConfigValidationError) as exc_info:
                manager.load_all_configs()

            assert "配置验证失败" in str(exc_info.value)

        finally:
            # 恢复文件
            os.rename(self.config_dir / "forecasting.yaml", invalid_file)
            os.rename(
                self.config_dir / "forecasting_backup.yaml",
                self.config_dir / "forecasting.yaml",
            )


class TestGlobalConfigManager:
    """测试全局配置管理器"""

    def test_config_manager_instance(self):
        """测试全局实例"""
        # 重置全局实例以便测试
        import importlib
        import src.core.config

        importlib.reload(src.core.config)

        # 获取全局实例
        from src.core.config import config_manager

        assert isinstance(config_manager, ConfigManager)

        # 应该已经自动加载了配置
        assert hasattr(config_manager, "_configs")
        assert config_manager._configs is not None


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
