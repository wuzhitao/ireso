"""
Pytest 配置和共享 fixture
"""

import pytest
import numpy as np
import pandas as pd
import tempfile
import shutil
from pathlib import Path


@pytest.fixture
def sample_data():
    """提供样本数据"""
    np.random.seed(42)
    X = pd.DataFrame(
        {
            "feature1": np.random.randn(100),
            "feature2": np.random.randn(100),
            "feature3": np.random.randn(100),
        }
    )
    y = pd.Series(2 * X["feature1"] + 3 * X["feature2"] + np.random.randn(100))
    return X, y


@pytest.fixture
def sample_classification_data():
    """提供分类样本数据"""
    np.random.seed(42)
    X = pd.DataFrame(
        {
            "feature1": np.random.randn(100),
            "feature2": np.random.randn(100),
        }
    )
    y = pd.Series(np.random.randint(0, 3, 100))
    return X, y


@pytest.fixture
def temp_dir():
    """提供临时目录"""
    temp_dir = tempfile.mkdtemp()
    yield temp_dir
    shutil.rmtree(temp_dir, ignore_errors=True)


@pytest.fixture
def mock_logger(mocker):
    """提供模拟的日志器"""
    return mocker.Mock()


@pytest.fixture
def mock_config_manager(mocker):
    """提供模拟的配置管理器"""
    mock = mocker.Mock()
    mock.get_ensemble_config.return_value = {}
    mock.get_model_config.return_value = {}
    return mock


@pytest.fixture(autouse=True)
def setup_test_environment():
    """设置测试环境（自动使用）"""
    # 设置随机种子以确保可重复性
    np.random.seed(42)

    # 忽略警告
    import warnings

    warnings.filterwarnings("ignore", category=UserWarning)
    warnings.filterwarnings("ignore", category=FutureWarning)
    warnings.filterwarnings("ignore", category=DeprecationWarning)

    yield

    # 测试后的清理（如果需要）
