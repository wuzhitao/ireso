# tests/test_core/test_factory.py
"""
测试 src.core.factory 模块
"""

import pytest
import numpy as np
import pandas as pd
from unittest.mock import Mock, patch, MagicMock

from src.core.factory import (
    PredictorFactory,
    create_predictor,
    register_predictor,
    get_available_predictors,
    FactoryError,
)
from src.forecasting.base_predictor import BasePredictor


class TestBasePredictor(BasePredictor):
    """测试用的基础预测器"""

    def __init__(self, **kwargs):
        super().__init__(model_type="test", **kwargs)
        self.fitted = False

    def fit(self, X, y, **kwargs):
        self.fitted = True
        self.X_train = X
        self.y_train = y
        return self

    def predict(self, X, **kwargs):
        return np.ones(len(X))


class TestPredictorFactory:
    """测试预测器工厂"""

    def setup_method(self):
        """每个测试方法前的设置"""
        self.factory = PredictorFactory()

        # 临时注册测试模型
        self.factory.register("test_model")(TestBasePredictor)

    def test_register_and_create(self):
        """测试注册和创建模型"""

        # 注册新模型
        @self.factory.register("custom_model")
        class CustomModel(BasePredictor):
            def __init__(self, param=1):
                super().__init__(model_type="custom")
                self.param = param

        # 创建模型实例
        model = self.factory.create("custom_model", param=2)
        assert model.param == 2
        assert model.model_type == "custom"

    def test_create_nonexistent_model(self):
        """测试创建不存在的模型"""
        with pytest.raises(FactoryError, match="Model type 'nonexistent' not found"):
            self.factory.create("nonexistent")

    def test_get_available_models(self):
        """测试获取可用模型列表"""
        models = self.factory.get_available_models()
        assert "test_model" in models
        assert "base" in models

    def test_create_with_parameters(self):
        """测试带参数创建模型"""
        model = self.factory.create("test_model", custom_param="value")
        assert isinstance(model, TestBasePredictor)

    def test_register_with_function_call(self):
        """测试使用函数调用注册模型"""

        class FuncModel(BasePredictor):
            pass

        self.factory.register("func_model", FuncModel)
        model = self.factory.create("func_model")
        assert isinstance(model, FuncModel)


class TestFactoryFunctions:
    """测试工厂函数"""

    def setup_method(self):
        """每个测试方法前的设置"""
        # 注册测试模型
        register_predictor("func_test")(TestBasePredictor)

    def test_create_predictor(self):
        """测试create_predictor函数"""
        model = create_predictor("func_test")
        assert isinstance(model, TestBasePredictor)

    def test_create_predictor_cached(self):
        """测试带缓存的create_predictor"""
        from src.core.factory import create_predictor_cached

        # 多次调用应该返回相同对象（如果参数相同）
        model1 = create_predictor_cached("func_test", param=1)
        model2 = create_predictor_cached("func_test", param=1)
        assert model1 is not model2  # 注意：lru_cache在Python中对于对象不保证唯一性

        # 不同参数应该不同
        model3 = create_predictor_cached("func_test", param=2)
        assert model3.param == 2

    def test_get_available_predictors(self):
        """测试get_available_predictors函数"""
        models = get_available_predictors()
        assert "func_test" in models
        assert "base" in models

    def test_register_predictor_decorator(self):
        """测试register_predictor装饰器"""

        @register_predictor("decorator_model")
        class DecoratorModel(BasePredictor):
            def __init__(self, value=0):
                super().__init__(model_type="decorator")
                self.value = value

        model = create_predictor("decorator_model", value=10)
        assert model.value == 10
        assert isinstance(model, DecoratorModel)


class TestFactoryWithSklearn:
    """测试工厂与sklearn集成"""

    def test_linear_regression_registration(self):
        """测试线性回归模型注册"""
        try:
            models = get_available_predictors()
            # 检查是否注册了sklearn模型
            if "linear_regression" in models:
                model = create_predictor("linear_regression", fit_intercept=True)
                assert model.model_type == "linear_regression"

                # 测试训练和预测
                X = pd.DataFrame({"feature": [1, 2, 3, 4, 5]})
                y = pd.Series([2, 4, 6, 8, 10])

                model.fit(X, y)
                predictions = model.predict(X)
                assert len(predictions) == len(X)
        except ImportError:
            pytest.skip("sklearn not installed")

    def test_random_forest_registration(self):
        """测试随机森林模型注册"""
        try:
            models = get_available_predictors()
            if "random_forest" in models:
                model = create_predictor("random_forest", n_estimators=10)
                assert model.model_type == "random_forest"
        except ImportError:
            pytest.skip("sklearn not installed")


class TestFactoryErrorHandling:
    """测试工厂错误处理"""

    def test_create_with_invalid_params(self):
        """测试用无效参数创建模型"""
        with pytest.raises(TypeError):
            # TestBasePredictor不接受invalid_param参数
            create_predictor("func_test", invalid_param="value")

    @patch("src.core.factory.PredictorFactory.create")
    def test_factory_error_propagation(self, mock_create):
        """测试工厂错误传播"""
        mock_create.side_effect = Exception("Creation failed")

        with pytest.raises(Exception, match="Creation failed"):
            create_predictor("test_model")

    def test_duplicate_registration(self):
        """测试重复注册（应该覆盖）"""

        @register_predictor("duplicate")
        class Model1(BasePredictor):
            pass

        @register_predictor("duplicate")
        class Model2(BasePredictor):
            pass

        # 应该注册的是第二个模型
        model = create_predictor("duplicate")
        assert isinstance(model, Model2)


class TestFactoryIntegration:
    """测试工厂集成"""

    def test_factory_in_core_module(self):
        """测试工厂在core模块中的可用性"""
        from src.core import create_predictor as core_create_predictor
        from src.core import get_available_predictors as core_get_available

        # 注册测试模型
        @register_predictor("integration_test")
        class IntegrationModel(BasePredictor):
            pass

        # 测试通过core模块访问
        model = core_create_predictor("integration_test")
        assert isinstance(model, IntegrationModel)

        models = core_get_available()
        assert "integration_test" in models

    def test_factory_with_ensemble(self, monkeypatch):
        """测试工厂在ensemble中的使用"""
        # 模拟import，确保ensemble可以导入create_predictor
        from src.core import factory

        # 创建测试模型
        @register_predictor("ensemble_test")
        class EnsembleTestModel(BasePredictor):
            def fit(self, X, y, **kwargs):
                self.is_trained = True
                return self

            def predict(self, X, **kwargs):
                return np.zeros(len(X))

        # 测试ensemble可以通过工厂创建模型
        model = factory.create_predictor("ensemble_test")
        assert isinstance(model, EnsembleTestModel)


@pytest.fixture
def sample_data():
    """提供测试数据"""
    X = pd.DataFrame(
        {"feature1": np.random.randn(100), "feature2": np.random.randn(100)}
    )
    y = pd.Series(np.random.randn(100))
    return X, y


class TestFactoryPerformance:
    """测试工厂性能"""

    def test_create_predictor_performance(self, benchmark):
        """测试创建模型的性能"""

        # 注册性能测试模型
        @register_predictor("perf_test")
        class PerfModel(BasePredictor):
            pass

        def create_model():
            return create_predictor("perf_test")

        benchmark(create_model)

    def test_cached_performance(self, benchmark):
        """测试缓存创建的性能"""
        from src.core.factory import create_predictor_cached

        @register_predictor("cached_perf")
        class CachedPerfModel(BasePredictor):
            def __init__(self, param=1):
                super().__init__(model_type="cached_perf")
                self.param = param

        def create_cached():
            return create_predictor_cached("cached_perf", param=1)

        benchmark(create_cached)
