# [file name]: test_exceptions.py
"""
core模块异常类测试
测试所有自定义异常类
"""

from pathlib import Path
import pytest
import sys
from functools import wraps

sys.path.insert(0, str(Path(__file__).parent.parent))

from src.core.exceptions import *


class TestBaseProjectError:
    """测试基础项目异常"""

    def test_basic_initialization(self):
        """测试基础初始化"""
        error = BaseProjectError("测试错误消息")

        assert str(error) == "[UNKNOWN_ERROR] 测试错误消息"
        assert error.message == "测试错误消息"
        assert error.error_code == "UNKNOWN_ERROR"
        assert error.details == {}

    def test_custom_error_code(self):
        """测试自定义错误码"""
        error = BaseProjectError("测试错误", error_code="TEST_ERROR")

        assert error.error_code == "TEST_ERROR"
        assert str(error) == "[TEST_ERROR] 测试错误"

    def test_with_details(self):
        """测试带详情"""
        details = {"file": "test.txt", "line": 42}
        error = BaseProjectError("测试错误", error_code="TEST_ERROR", details=details)

        assert error.details == details
        assert error.details["file"] == "test.txt"
        assert error.details["line"] == 42

    def test_to_dict(self):
        """测试转换为字典"""
        error = BaseProjectError(
            message="测试错误消息", error_code="TEST_ERROR", details={"key": "value"}
        )

        error_dict = error.to_dict()

        assert error_dict == {
            "error_code": "TEST_ERROR",
            "message": "测试错误消息",
            "details": {"key": "value"},
        }


class TestConfigExceptions:
    """测试配置相关异常"""

    def test_config_error(self):
        """测试配置错误基类"""
        error = ConfigError("配置错误", config_path="/path/to/config.yaml")

        assert isinstance(error, BaseProjectError)
        assert error.error_code == "CONFIG_ERROR"
        assert error.details["config_path"] == "/path/to/config.yaml"

    def test_config_file_not_found_error(self):
        """测试配置文件不存在异常"""
        error = ConfigFileNotFoundError("/path/to/missing.yaml")

        assert error.error_code == "CONFIG_FILE_NOT_FOUND"
        assert "配置文件不存在" in error.message
        assert "/path/to/missing.yaml" in error.message
        assert error.details["config_path"] == "/path/to/missing.yaml"

    def test_config_parse_error(self):
        """测试配置文件解析错误"""
        error = ConfigParseError(
            config_path="/path/to/config.yaml", parse_error="无效的YAML格式"
        )

        assert error.error_code == "CONFIG_PARSE_ERROR"
        assert "配置文件解析失败" in error.message
        assert "/path/to/config.yaml" in error.message
        assert error.details["parse_error"] == "无效的YAML格式"

    def test_config_validation_error(self):
        """测试配置验证错误"""
        validation_errors = ["参数A必须大于0", "参数B必须在1-100之间"]

        error = ConfigValidationError(
            config_path="/path/to/config.yaml", validation_errors=validation_errors
        )

        assert error.error_code == "CONFIG_VALIDATION_ERROR"
        assert "配置验证失败" in error.message
        assert error.details["validation_errors"] == validation_errors


class TestDataExceptions:
    """测试数据相关异常"""

    def test_data_error(self):
        """测试数据错误基类"""
        error = DataError("数据错误", data_source="database")

        assert error.error_code == "DATA_ERROR"
        assert error.details["data_source"] == "database"

    def test_data_load_error(self):
        """测试数据加载错误"""
        error = DataLoadError(data_path="/path/to/data.csv", load_error="文件不存在")

        assert error.error_code == "DATA_LOAD_ERROR"
        assert "数据加载失败" in error.message
        assert error.details["load_error"] == "文件不存在"
        assert error.details["data_source"] == "/path/to/data.csv"

    def test_data_validation_error(self):
        """测试数据验证错误"""
        validation_errors = ["列A缺失", "列B类型错误"]

        error = DataValidationError(
            data_source="/path/to/data.csv", validation_errors=validation_errors
        )

        assert error.error_code == "DATA_VALIDATION_ERROR"
        assert "数据验证失败" in error.message
        assert error.details["validation_errors"] == validation_errors

    def test_data_transformation_error(self):
        """测试数据转换错误"""
        error = DataTransformationError(
            transformation_type="normalization", error_message="标准差为0"
        )

        assert error.error_code == "DATA_TRANSFORMATION_ERROR"
        assert "数据转换失败" in error.message
        assert error.details["transformation_type"] == "normalization"

    def test_missing_data_error(self):
        """测试数据缺失错误"""
        missing_columns = ["column_a", "column_b", "column_c"]

        error = MissingDataError(
            data_source="/path/to/data.csv", missing_columns=missing_columns
        )

        assert error.error_code == "MISSING_DATA_ERROR"
        assert "数据缺失" in error.message
        assert error.details["missing_columns"] == missing_columns

    def test_out_of_memory_error(self):
        """测试内存不足错误"""
        error = OutOfMemoryError(operation="数据处理", memory_required="8GB")

        assert error.error_code == "OUT_OF_MEMORY_ERROR"
        assert "内存不足" in error.message
        assert error.details["operation"] == "数据处理"
        assert error.details["memory_required"] == "8GB"


class TestFeatureEngineeringExceptions:
    """测试特征工程相关异常"""

    def test_feature_engineering_error(self):
        """测试特征工程错误"""
        error = FeatureEngineeringError(
            message="特征提取失败", feature_type="temporal_features"
        )

        assert error.error_code == "FEATURE_ENGINEERING_ERROR"
        assert error.details["feature_type"] == "temporal_features"

    def test_feature_extraction_error(self):
        """测试特征提取错误"""
        error = FeatureExtractionError(
            extraction_method="PCA", error_message="协方差矩阵奇异"
        )

        assert error.error_code == "FEATURE_EXTRACTION_ERROR"
        assert "特征提取失败" in error.message
        assert error.details["extraction_method"] == "PCA"

    def test_feature_selection_error(self):
        """测试特征选择错误"""
        error = FeatureSelectionError(
            selection_method="recursive_feature_elimination",
            error_message="迭代过程中出错",
        )

        assert error.error_code == "FEATURE_SELECTION_ERROR"
        assert "特征选择失败" in error.message
        assert error.details["selection_method"] == "recursive_feature_elimination"


class TestModelExceptions:
    """测试模型相关异常"""

    def test_model_error(self):
        """测试模型错误"""
        error = ModelError("模型错误", model_name="RandomForest")

        assert error.error_code == "MODEL_ERROR"
        assert error.details["model_name"] == "RandomForest"

    def test_model_load_error(self):
        """测试模型加载错误"""
        error = ModelLoadError(model_path="/path/to/model.pkl", load_error="文件损坏")

        assert error.error_code == "MODEL_LOAD_ERROR"
        assert "模型加载失败" in error.message
        assert error.details["model_path"] == "/path/to/model.pkl"
        assert error.details["load_error"] == "文件损坏"

    def test_model_save_error(self):
        """测试模型保存错误"""
        error = ModelSaveError(
            model_path="/path/to/model.pkl", save_error="磁盘空间不足"
        )

        assert error.error_code == "MODEL_SAVE_ERROR"
        assert "模型保存失败" in error.message
        assert error.details["model_path"] == "/path/to/model.pkl"
        assert error.details["save_error"] == "磁盘空间不足"

    def test_model_training_error(self):
        """测试模型训练错误"""
        error = ModelTrainingError(
            model_name="NeuralNetwork", training_error="梯度爆炸"
        )

        assert error.error_code == "MODEL_TRAINING_ERROR"
        assert "模型训练失败" in error.message
        assert error.details["training_error"] == "梯度爆炸"

    def test_model_prediction_error(self):
        """测试模型预测错误"""
        error = ModelPredictionError(
            model_name="TimeSeriesModel", prediction_error="输入形状不匹配"
        )

        assert error.error_code == "MODEL_PREDICTION_ERROR"
        assert "模型预测失败" in error.message
        assert error.details["prediction_error"] == "输入形状不匹配"

    def test_model_validation_error(self):
        """测试模型验证错误"""
        error = ModelValidationError(
            model_name="RegressionModel", validation_error="R²为负值"
        )

        assert error.error_code == "MODEL_VALIDATION_ERROR"
        assert "模型验证失败" in error.message
        assert error.details["validation_error"] == "R²为负值"

    def test_hyperparameter_error(self):
        """测试超参数错误"""
        error = HyperparameterError(model_name="SVM", param_name="C", param_value=-1.0)

        assert error.error_code == "HYPERPARAMETER_ERROR"
        assert "无效的超参数" in error.message
        assert error.details["param_name"] == "C"
        assert error.details["param_value"] == -1.0


class TestPredictionExceptions:
    """测试预测相关异常"""

    def test_prediction_error(self):
        """测试预测错误"""
        error = PredictionError("预测错误", prediction_type="load_forecast")

        assert error.error_code == "PREDICTION_ERROR"
        assert error.details["prediction_type"] == "load_forecast"

    def test_forecast_error(self):
        """测试预测错误"""
        error = ForecastError(model_name="ARIMA", forecast_error="时间序列不平稳")

        assert error.error_code == "FORECAST_ERROR"
        assert "预测失败" in error.message
        assert error.details["forecast_error"] == "时间序列不平稳"

    def test_validation_error(self):
        """测试验证错误"""
        error = ValidationError(
            validation_type="cross_validation", error_message="折叠数大于样本数"
        )

        assert error.error_code == "VALIDATION_ERROR"
        assert "验证失败" in error.message
        assert error.details["validation_type"] == "cross_validation"

    def test_fusion_error(self):
        """测试模型融合错误"""
        error = FusionError(fusion_method="weighted_average", error_message="权重和为0")

        assert error.error_code == "FUSION_ERROR"
        assert "模型融合失败" in error.message
        assert error.details["fusion_method"] == "weighted_average"

    def test_scenario_clustering_error(self):
        """测试场景聚类错误"""
        error = ScenarioClusteringError(
            clustering_method="kmeans", error_message="k值无效"
        )

        assert error.error_code == "SCENARIO_CLUSTERING_ERROR"
        assert "场景聚类失败" in error.message
        assert error.details["clustering_method"] == "kmeans"


class TestOptimizationExceptions:
    """测试优化相关异常"""

    def test_optimization_error(self):
        """测试优化错误"""
        error = OptimizationError("优化错误", solver_name="gurobi")

        assert error.error_code == "OPTIMIZATION_ERROR"
        assert error.details["solver_name"] == "gurobi"

    def test_solver_error(self):
        """测试求解器错误"""
        error = SolverError(solver_name="cplex", solver_error="许可证无效")

        assert error.error_code == "SOLVER_ERROR"
        assert "求解器失败" in error.message
        assert error.details["solver_error"] == "许可证无效"

    def test_infeasible_solution_error(self):
        """测试无可行解错误"""
        constraint_violations = ["约束1: x <= 0", "约束2: x >= 10"]

        error = InfeasibleSolutionError(
            problem_type="storage_optimization",
            constraint_violations=constraint_violations,
        )

        assert error.error_code == "INFEASIBLE_SOLUTION_ERROR"
        assert "优化问题无可行解" in error.message
        assert error.details["problem_type"] == "storage_optimization"
        assert error.details["constraint_violations"] == constraint_violations

    def test_unbounded_solution_error(self):
        """测试无界解错误"""
        error = UnboundedSolutionError(problem_type="profit_maximization")

        assert error.error_code == "UNBOUNDED_SOLUTION_ERROR"
        assert "优化问题无界" in error.message
        assert error.details["problem_type"] == "profit_maximization"

    def test_timeout_error(self):
        """测试超时错误"""
        error = TimeoutError(solver_name="gurobi", time_limit=300)

        assert error.error_code == "TIMEOUT_ERROR"
        assert "求解超时" in error.message
        assert error.details["time_limit"] == 300


class TestPipelineExceptions:
    """测试管道相关异常"""

    def test_pipeline_error(self):
        """测试管道错误"""
        error = PipelineError("管道错误", pipeline_stage="data_loading")

        assert error.error_code == "PIPELINE_ERROR"
        assert error.details["pipeline_stage"] == "data_loading"

    def test_processing_error(self):
        """测试处理错误"""
        error = ProcessingError(
            processing_type="data_cleaning", error_message="缺失值过多"
        )

        assert error.error_code == "PROCESSING_ERROR"
        assert "处理失败" in error.message
        assert error.details["processing_type"] == "data_cleaning"

    def test_serialization_error(self):
        """测试序列化错误"""
        error = SerializationError(
            object_type="DataFrame", error_message="无法序列化datetime对象"
        )

        assert error.error_code == "SERIALIZATION_ERROR"
        assert "序列化失败" in error.message
        assert error.details["object_type"] == "DataFrame"

    def test_deserialization_error(self):
        """测试反序列化错误"""
        error = DeserializationError(
            object_type="Model", error_message="pickle版本不兼容"
        )

        assert error.error_code == "DESERIALIZATION_ERROR"
        assert "反序列化失败" in error.message
        assert error.details["object_type"] == "Model"


class TestInterfaceExceptions:
    """测试接口相关异常"""

    def test_interface_error(self):
        """测试接口错误"""
        error = InterfaceError("接口错误", interface_type="REST_API")

        assert error.error_code == "INTERFACE_ERROR"
        assert error.details["interface_type"] == "REST_API"

    def test_api_connection_error(self):
        """测试API连接错误"""
        error = APIConnectionError(
            endpoint="https://api.example.com/data", connection_error="连接超时"
        )

        assert error.error_code == "API_CONNECTION_ERROR"
        assert "API连接失败" in error.message
        assert error.details["endpoint"] == "https://api.example.com/data"
        assert error.details["connection_error"] == "连接超时"

    def test_api_response_error(self):
        """测试API响应错误"""
        error = APIResponseError(
            endpoint="https://api.example.com/data",
            status_code=500,
            response_body="Internal Server Error",
        )

        assert error.error_code == "API_RESPONSE_ERROR"
        assert "API响应错误" in error.message
        assert error.details["endpoint"] == "https://api.example.com/data"
        assert error.details["status_code"] == 500
        assert error.details["response_body"] == "Internal Server Error"

    def test_database_error(self):
        """测试数据库错误"""
        error = DatabaseError(database_type="PostgreSQL", error_message="连接池耗尽")

        assert error.error_code == "DATABASE_ERROR"
        assert "数据库操作失败" in error.message
        assert error.details["database_type"] == "PostgreSQL"

    def test_kafka_error(self):
        """测试Kafka错误"""
        error = KafkaError(kafka_operation="produce", error_message="Broker不可用")

        assert error.error_code == "KAFKA_ERROR"
        assert "Kafka操作失败" in error.message
        assert error.details["kafka_operation"] == "produce"


class TestSystemExceptions:
    """测试系统相关异常"""

    def test_system_error(self):
        """测试系统错误"""
        error = SystemError("系统错误", component="scheduler")

        assert error.error_code == "SYSTEM_ERROR"
        assert error.details["component"] == "scheduler"

    def test_resource_unavailable_error(self):
        """测试资源不可用错误"""
        error = ResourceUnavailableError(
            resource_type="GPU", resource_name="NVIDIA_Tesla_V100"
        )

        assert error.error_code == "RESOURCE_UNAVAILABLE_ERROR"
        assert "资源不可用" in error.message
        assert error.details["resource_type"] == "GPU"
        assert error.details["resource_name"] == "NVIDIA_Tesla_V100"

    def test_dependency_error(self):
        """测试依赖错误"""
        error = DependencyError(
            dependency_name="tensorflow", dependency_version="2.12.0"
        )

        assert error.error_code == "DEPENDENCY_ERROR"
        assert "依赖错误" in error.message
        assert error.details["dependency_name"] == "tensorflow"
        assert error.details["dependency_version"] == "2.12.0"

    def test_permission_error(self):
        """测试权限错误"""
        error = PermissionError(operation="write_file", path="/etc/system/config")

        assert error.error_code == "PERMISSION_ERROR"
        assert "权限不足" in error.message
        assert error.details["operation"] == "write_file"
        assert error.details["path"] == "/etc/system/config"


class TestBusinessLogicExceptions:
    """测试业务逻辑异常"""

    def test_business_logic_error(self):
        """测试业务逻辑错误"""
        error = BusinessLogicError("业务逻辑错误", business_rule="storage_constraint")

        assert error.error_code == "BUSINESS_LOGIC_ERROR"
        assert error.details["business_rule"] == "storage_constraint"

    def test_constraint_violation_error(self):
        """测试约束违反错误"""
        error = ConstraintViolationError(
            constraint_name="soc_min", constraint_value=0.1, actual_value=-0.05
        )

        assert error.error_code == "CONSTRAINT_VIOLATION_ERROR"
        assert "约束违反" in error.message
        assert error.details["constraint_name"] == "soc_min"
        assert error.details["constraint_value"] == 0.1
        assert error.details["actual_value"] == -0.05

    def test_state_error(self):
        """测试状态错误"""
        error = StateError(
            current_state="idle", expected_state="running", operation="start_processing"
        )

        assert error.error_code == "STATE_ERROR"
        assert "状态错误" in error.message
        assert error.details["current_state"] == "idle"
        assert error.details["expected_state"] == "running"
        assert error.details["operation"] == "start_processing"


class TestUtilityFunctions:
    """测试工具函数"""

    def test_handle_exception_decorator(self):
        """测试异常处理装饰器"""
        from src.core.exceptions import handle_exception, SystemError

        @handle_exception
        def normal_function():
            return "正常结果"

        @handle_exception
        def raises_base_error():
            raise BaseProjectError("已知错误")

        @handle_exception
        def raises_unknown_error():
            raise ValueError("未知错误")

        # 正常函数应该返回结果
        result = normal_function()
        assert result == "正常结果"

        # 已知异常应该直接抛出
        with pytest.raises(BaseProjectError) as exc_info:
            raises_base_error()
        assert "已知错误" in str(exc_info.value)

        # 未知异常应该包装为SystemError
        with pytest.raises(SystemError) as exc_info:
            raises_unknown_error()
        assert "未处理的异常" in str(exc_info.value)
        assert exc_info.value.details["exception_type"] == "ValueError"

    def test_exception_to_dict(self):
        """测试异常转换为字典"""
        from src.core.exceptions import exception_to_dict

        # 测试自定义异常
        custom_error = BaseProjectError(
            "测试错误", error_code="TEST_ERROR", details={"key": "value"}
        )

        custom_dict = exception_to_dict(custom_error)
        assert custom_dict == {
            "error_code": "TEST_ERROR",
            "message": "测试错误",
            "details": {"key": "value"},
        }

        # 测试标准异常
        std_error = ValueError("标准错误")
        std_dict = exception_to_dict(std_error)

        assert std_dict["error_code"] == "UNKNOWN_ERROR"
        assert std_dict["message"] == "标准错误"
        assert "exception_type" in std_dict["details"]
        assert std_dict["details"]["exception_type"] == "ValueError"

    def test_create_error_response(self):
        """测试创建错误响应"""
        from src.core.exceptions import create_error_response
        import json

        error = BaseProjectError(
            "测试错误", error_code="TEST_ERROR", details={"file": "test.txt"}
        )

        response = create_error_response(error, status_code=400)

        assert response["success"] is False
        assert response["status_code"] == 400
        assert "timestamp" in response
        assert "error" in response

        error_info = response["error"]
        assert error_info["error_code"] == "TEST_ERROR"
        assert error_info["message"] == "测试错误"
        assert error_info["details"]["file"] == "test.txt"

        # 测试标准异常
        std_error = ValueError("参数错误")
        std_response = create_error_response(std_error)

        assert std_response["error"]["error_code"] == "UNKNOWN_ERROR"
        assert std_response["error"]["message"] == "参数错误"


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
