# src/core/factory.py
"""
模型工厂模块
"""

from typing import Dict, Any, Optional, Type, Union, Callable
import importlib
import warnings
from functools import lru_cache

from ..forecasting.base_predictor import BasePredictor
from .exceptions import BaseProjectError


class FactoryError(BaseProjectError):
    """工厂错误基类"""

    pass


class PredictorFactory:
    """预测模型工厂（简化版）"""

    def __init__(self):
        self._model_registry: Dict[str, Union[Type, Callable]] = {}
        self._register_builtin_models()

    def register(self, model_type: str, model_class: Optional[Type] = None):
        """注册模型类"""

        def decorator(model_cls: Type):
            self._model_registry[model_type.lower()] = model_cls
            return model_cls

        if model_class is not None:
            decorator(model_class)
            return model_class

        return decorator

    def _register_builtin_models(self):
        """注册内置模型"""
        # 注册基础预测器
        self.register("base")(BasePredictor)

        # 尝试注册 sklearn 模型
        try:
            from sklearn.linear_model import LinearRegression
            from sklearn.ensemble import RandomForestRegressor

            class LinearRegressionWrapper(BasePredictor):
                def __init__(self, **kwargs):
                    super().__init__(model_type="linear_regression", **kwargs)
                    self.model = LinearRegression(**kwargs)

                def fit(self, X, y, **kwargs):
                    self.model.fit(X, y)
                    self.is_trained = True
                    return self

                def predict(self, X, **kwargs):
                    return self.model.predict(X)

            class RandomForestWrapper(BasePredictor):
                def __init__(self, **kwargs):
                    super().__init__(model_type="random_forest", **kwargs)
                    self.model = RandomForestRegressor(**kwargs)

                def fit(self, X, y, **kwargs):
                    self.model.fit(X, y)
                    self.is_trained = True
                    return self

                def predict(self, X, **kwargs):
                    return self.model.predict(X)

            self.register("linear_regression")(LinearRegressionWrapper)
            self.register("random_forest")(RandomForestWrapper)

        except ImportError:
            warnings.warn("sklearn not installed, skipping sklearn models")

    def create(self, model_type: str, **kwargs) -> BasePredictor:
        """创建模型实例"""
        model_type = model_type.lower()

        if model_type not in self._model_registry:
            available = list(self._model_registry.keys())
            raise FactoryError(
                f"Model type '{model_type}' not found. Available: {available}"
            )

        model_class = self._model_registry[model_type]
        return model_class(**kwargs)

    def get_available_models(self) -> list:
        """获取可用模型列表"""
        return list(self._model_registry.keys())


# 创建全局工厂实例
_factory_instance = PredictorFactory()


# 公共接口
def register_predictor(model_type: str, model_class: Optional[Type] = None):
    """注册预测模型"""
    return _factory_instance.register(model_type, model_class)


def create_predictor(model_type: str, **kwargs) -> BasePredictor:
    """创建预测模型"""
    return _factory_instance.create(model_type, **kwargs)


@lru_cache(maxsize=32)
def create_predictor_cached(model_type: str, **kwargs) -> BasePredictor:
    """创建预测模型（带缓存）"""
    return create_predictor(model_type, **kwargs)


def get_available_predictors() -> list:
    """获取可用预测模型列表"""
    return _factory_instance.get_available_models()
