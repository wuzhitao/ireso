import os
import yaml
from typing import Dict, Any, Optional, List, Union
from pathlib import Path
from dataclasses import dataclass, field
from datetime import datetime
import json
from .exceptions import ConfigParseError, ConfigValidationError


@dataclass
class ForecastConfig:
    """预测模块配置"""

    models: List[str] = field(default_factory=list)
    train_test_split: float = 0.8
    mape_threshold: float = 10.0
    n_clusters: int = 3
    forecast_horizon: int = 24
    confidence_level: float = 0.95

    def validate(self):
        """验证配置参数"""
        errors = []

        if not 0.1 <= self.train_test_split <= 0.9:
            errors.append(
                f"train_test_split必须在0.1到0.9之间，当前值: {self.train_test_split}"
            )

        if self.mape_threshold <= 0:
            errors.append(f"mape_threshold必须大于0，当前值: {self.mape_threshold}")

        if self.n_clusters < 1:
            errors.append(f"n_clusters必须大于等于1，当前值: {self.n_clusters}")

        if self.forecast_horizon < 1:
            errors.append(
                f"forecast_horizon必须大于等于1，当前值: {self.forecast_horizon}"
            )

        if not 0.5 <= self.confidence_level <= 0.99:
            errors.append(
                f"confidence_level必须在0.5到0.99之间，当前值: {self.confidence_level}"
            )

        return errors


@dataclass
class OptimizationConfig:
    """优化模块配置"""

    storage_capacity: float = 1000.0
    storage_power: float = 500.0
    min_soc: float = 0.1
    max_soc: float = 0.9
    efficiency: float = 0.95
    initial_soc: float = 0.5
    max_purchase_power: float = 1000.0
    solver_time_limit: int = 300
    energy_prices: Optional[Dict[str, float]] = field(default_factory=dict)

    def validate(self):
        """验证配置参数"""
        errors = []

        if self.storage_capacity <= 0:
            errors.append(f"storage_capacity必须大于0，当前值: {self.storage_capacity}")

        if self.storage_power <= 0:
            errors.append(f"storage_power必须大于0，当前值: {self.storage_power}")

        if not 0 <= self.min_soc <= 1:
            errors.append(f"min_soc必须在0到1之间，当前值: {self.min_soc}")

        if not 0 <= self.max_soc <= 1:
            errors.append(f"max_soc必须在0到1之间，当前值: {self.max_soc}")

        if self.min_soc >= self.max_soc:
            errors.append(
                f"min_soc必须小于max_soc，当前值: min={self.min_soc}, max={self.max_soc}"
            )

        if not 0 < self.efficiency <= 1:
            errors.append(f"efficiency必须在0到1之间，当前值: {self.efficiency}")

        if not 0 <= self.initial_soc <= 1:
            errors.append(f"initial_soc必须在0到1之间，当前值: {self.initial_soc}")

        if self.max_purchase_power <= 0:
            errors.append(
                f"max_purchase_power必须大于0，当前值: {self.max_purchase_power}"
            )

        if self.solver_time_limit < 1:
            errors.append(
                f"solver_time_limit必须大于等于1，当前值: {self.solver_time_limit}"
            )

        return errors


@dataclass
class BaseConfig:
    """基础配置"""

    project_name: str = "源网荷储系统"
    environment: str = "development"
    log_level: str = "INFO"
    data_dir: str = "./data"
    results_dir: str = "./results"
    cache_dir: str = "./cache"
    enable_cache: bool = True
    cache_ttl: int = 3600  # 缓存有效期（秒）

    def validate(self):
        """验证配置参数"""
        errors = []

        valid_environments = ["development", "testing", "staging", "production"]
        if self.environment not in valid_environments:
            errors.append(
                f"environment必须是{valid_environments}之一，当前值: {self.environment}"
            )

        valid_log_levels = ["DEBUG", "INFO", "WARNING", "ERROR", "CRITICAL"]
        if self.log_level not in valid_log_levels:
            errors.append(
                f"log_level必须是{valid_log_levels}之一，当前值: {self.log_level}"
            )

        return errors


class ConfigManager:
    """配置管理器（支持验证、热重载和环境变量覆盖）"""

    def __init__(self, config_dir: str = "./config"):
        self.config_dir = Path(config_dir)
        self._configs: Dict[str, Any] = {}
        self._loaded_time: Dict[str, datetime] = {}
        self._default_configs = self._create_default_configs()

    def _create_default_configs(self) -> Dict[str, Any]:
        """创建默认配置"""
        return {
            "base": {
                "project_name": "源网荷储系统",
                "environment": "development",
                "log_level": "INFO",
                "data_dir": "./data",
                "results_dir": "./results",
                "cache_dir": "./cache",
                "enable_cache": True,
                "cache_ttl": 3600,
            },
            "forecasting": {
                "models": ["arima", "prophet", "lstm"],
                "training": {
                    "train_test_split": 0.8,
                    "cross_validation": True,
                    "cv_folds": 5,
                },
                "validation": {
                    "mape_threshold": 10.0,
                    "enable_early_stopping": True,
                },
                "clustering": {
                    "n_clusters": 3,
                    "method": "kmeans",
                },
                "forecast": {
                    "horizon": 24,
                    "confidence_level": 0.95,
                },
            },
            "optimization": {
                "storage": {
                    "capacity_kwh": 1000.0,
                    "power_kw": 500.0,
                    "min_soc": 0.1,
                    "max_soc": 0.9,
                    "efficiency_charge": 0.95,
                    "efficiency_discharge": 0.95,
                    "initial_soc": 0.5,
                },
                "grid": {
                    "max_purchase_power": 1000.0,
                    "price_scheme": "time_of_use",
                    "energy_prices": {
                        "peak": 1.2,
                        "off_peak": 0.6,
                        "shoulder": 0.8,
                    },
                },
                "solver": {
                    "name": "gurobi",
                    "time_limit_seconds": 300,
                    "mip_gap": 0.01,
                },
            },
        }

    def load_all_configs(self, use_env_vars: bool = True) -> None:
        """加载所有配置文件，支持环境变量覆盖"""
        config_files = {
            "base": "base.yaml",
            "forecasting": "forecasting.yaml",
            "optimization": "optimization.yaml",
        }

        for name, file_name in config_files.items():
            config_path = self.config_dir / file_name
            config_data = self._default_configs.get(name, {}).copy()

            if config_path.exists():
                try:
                    with open(config_path, "r", encoding="utf-8") as f:
                        file_config = yaml.safe_load(f) or {}
                        # 深度合并配置（文件配置覆盖默认配置）
                        config_data = self._deep_merge(config_data, file_config)
                        self._loaded_time[name] = datetime.now()
                except Exception as e:
                    raise ConfigParseError(
                        config_path=str(config_path),
                        parse_error=str(e),
                        error_code="CONFIG_LOAD_ERROR",
                    )
            else:
                print(f"提示: 使用默认配置，配置文件 {file_name} 不存在")

            # 环境变量覆盖
            if use_env_vars:
                config_data = self._apply_env_vars(
                    config_data, prefix=f"APP_{name.upper()}_"
                )

            self._configs[name] = config_data

            # 验证配置
            try:
                self._validate_config(name, config_data)
            except ConfigValidationError:
                raise

    def _deep_merge(self, base: Dict, update: Dict) -> Dict:
        """深度合并字典"""
        for key, value in update.items():
            if key in base and isinstance(base[key], dict) and isinstance(value, dict):
                base[key] = self._deep_merge(base[key], value)
            else:
                base[key] = value
        return base

    def _apply_env_vars(self, config: Dict, prefix: str = "") -> Dict:
        """应用环境变量覆盖"""
        import os

        def apply_to_dict(d, current_prefix):
            for key, value in d.items():
                env_key = f"{current_prefix}{key.upper()}"
                if isinstance(value, dict):
                    apply_to_dict(value, f"{env_key}_")
                elif env_key in os.environ:
                    env_value = os.environ[env_key]
                    # 尝试类型转换
                    if isinstance(value, bool):
                        d[key] = env_value.lower() in ("true", "1", "yes")
                    elif isinstance(value, int):
                        try:
                            d[key] = int(env_value)
                        except ValueError:
                            pass
                    elif isinstance(value, float):
                        try:
                            d[key] = float(env_value)
                        except ValueError:
                            pass
                    else:
                        d[key] = env_value
            return d

        return apply_to_dict(config.copy(), prefix)

    def _validate_config(self, config_name: str, config_data: Dict) -> None:
        """验证配置"""
        validation_errors = []

        if config_name == "forecasting":
            try:
                fc_config = self.get_forecast_config()
                errors = fc_config.validate()
                if errors:
                    validation_errors.extend(errors)
            except Exception as e:
                validation_errors.append(f"预测配置验证失败: {str(e)}")

        elif config_name == "optimization":
            try:
                opt_config = self.get_optimization_config()
                errors = opt_config.validate()
                if errors:
                    validation_errors.extend(errors)
            except Exception as e:
                validation_errors.append(f"优化配置验证失败: {str(e)}")

        elif config_name == "base":
            try:
                base_config = self.get_base_config()
                errors = base_config.validate()
                if errors:
                    validation_errors.extend(errors)
            except Exception as e:
                validation_errors.append(f"基础配置验证失败: {str(e)}")

        if validation_errors:
            raise ConfigValidationError(
                config_path=str(self.config_dir), validation_errors=validation_errors
            )

    def reload_if_changed(self) -> bool:
        """如果配置文件有变化则重新加载"""
        config_files = {
            "base": "base.yaml",
            "forecasting": "forecasting.yaml",
            "optimization": "optimization.yaml",
        }

        reloaded = False
        for name, file_name in config_files.items():
            config_path = self.config_dir / file_name
            if config_path.exists():
                last_modified = datetime.fromtimestamp(config_path.stat().st_mtime)
                if (
                    name not in self._loaded_time
                    or last_modified > self._loaded_time[name]
                ):
                    print(f"配置文件 {file_name} 已更新，重新加载...")
                    self.load_all_configs()
                    reloaded = True
                    break

        return reloaded

    def get(self, key: str, default: Any = None) -> Any:
        """获取配置值（支持点号分隔的键路径）"""
        keys = key.split(".")
        config = self._configs

        for k in keys:
            if isinstance(config, dict):
                config = config.get(k)
                if config is None:
                    return default
            else:
                return default
        return config

    def set(self, key: str, value: Any) -> None:
        """设置配置值（运行时动态修改）"""
        keys = key.split(".")
        config = self._configs

        for i, k in enumerate(keys[:-1]):
            if k not in config:
                config[k] = {}
            config = config[k]

        config[keys[-1]] = value

    def get_base_config(self) -> BaseConfig:
        """获取基础配置对象"""
        base_config = self.get("base", {})
        return BaseConfig(
            project_name=base_config.get("project_name", "源网荷储系统"),
            environment=base_config.get("environment", "development"),
            log_level=base_config.get("log_level", "INFO"),
            data_dir=base_config.get("data_dir", "./data"),
            results_dir=base_config.get("results_dir", "./results"),
            cache_dir=base_config.get("cache_dir", "./cache"),
            enable_cache=base_config.get("enable_cache", True),
            cache_ttl=base_config.get("cache_ttl", 3600),
        )

    def get_forecast_config(self) -> ForecastConfig:
        """获取预测配置对象"""
        fc_config = self.get("forecasting", {})
        return ForecastConfig(
            models=fc_config.get("models", []),
            train_test_split=fc_config.get("training", {}).get("train_test_split", 0.8),
            mape_threshold=fc_config.get("validation", {}).get("mape_threshold", 10.0),
            n_clusters=fc_config.get("clustering", {}).get("n_clusters", 3),
            forecast_horizon=fc_config.get("forecast", {}).get("horizon", 24),
            confidence_level=fc_config.get("forecast", {}).get(
                "confidence_level", 0.95
            ),
        )

    def get_optimization_config(self) -> OptimizationConfig:
        """获取优化配置对象"""
        opt_config = self.get("optimization", {})
        energy_prices = opt_config.get("grid", {}).get("energy_prices", {})

        return OptimizationConfig(
            storage_capacity=opt_config.get("storage", {}).get("capacity_kwh", 1000.0),
            storage_power=opt_config.get("storage", {}).get("power_kw", 500.0),
            min_soc=opt_config.get("storage", {}).get("min_soc", 0.1),
            max_soc=opt_config.get("storage", {}).get("max_soc", 0.9),
            efficiency=opt_config.get("storage", {}).get("efficiency_charge", 0.95),
            initial_soc=opt_config.get("storage", {}).get("initial_soc", 0.5),
            max_purchase_power=opt_config.get("grid", {}).get(
                "max_purchase_power", 1000.0
            ),
            solver_time_limit=opt_config.get("solver", {}).get(
                "time_limit_seconds", 300
            ),
            energy_prices=energy_prices,
        )

    def to_dict(self) -> Dict[str, Any]:
        """转换为字典格式"""
        return self._configs.copy()

    def save(self, config_name: str, file_path: Optional[str] = None) -> None:
        """保存配置到文件"""
        config_data = self._configs.get(config_name)
        if not config_data:
            raise ValueError(f"配置 {config_name} 不存在")

        if file_path is None:
            file_path = self.config_dir / f"{config_name}.yaml"

        path = Path(file_path)
        path.parent.mkdir(exist_ok=True, parents=True)

        with open(path, "w", encoding="utf-8") as f:
            yaml.dump(config_data, f, allow_unicode=True, sort_keys=False)

    def dump_json(self) -> str:
        """以JSON格式导出所有配置"""
        return json.dumps(self._configs, ensure_ascii=False, indent=2, default=str)


# 全局配置实例
config_manager = ConfigManager()
config_manager.load_all_configs()
