# src/core/exceptions.py
"""
自定义异常类，用于整个项目的统一异常处理
"""


class BaseProjectError(Exception):
    """项目基础异常类"""

    def __init__(self, message: str, error_code: str = None, details: dict = None):
        """
        初始化异常

        Args:
            message: 异常消息
            error_code: 错误代码
            details: 错误详情
        """
        super().__init__(message)
        self.message = message
        self.error_code = error_code or "UNKNOWN_ERROR"
        self.details = details or {}

    def __str__(self):
        """字符串表示"""
        return f"[{self.error_code}] {self.message}"

    def to_dict(self):
        """转换为字典格式"""
        return {
            "error_code": self.error_code,
            "message": self.message,
            "details": self.details,
        }


# ============================================================================
# 配置相关异常
# ============================================================================


class ConfigError(BaseProjectError):
    """配置错误基类"""

    def __init__(self, message: str, config_path: str = None, **kwargs):
        error_code = kwargs.pop("error_code", "CONFIG_ERROR")
        details = kwargs.pop("details", {})
        if config_path:
            details["config_path"] = config_path
        super().__init__(message, error_code, details)


class ConfigFileNotFoundError(ConfigError):
    """配置文件不存在"""

    def __init__(self, config_path: str, **kwargs):
        message = f"配置文件不存在: {config_path}"
        kwargs.setdefault("error_code", "CONFIG_FILE_NOT_FOUND")
        super().__init__(message, config_path, **kwargs)


class ConfigParseError(ConfigError):
    """配置文件解析错误"""

    def __init__(self, config_path: str, parse_error: str, **kwargs):
        message = f"配置文件解析失败: {config_path} - {parse_error}"
        kwargs.setdefault("error_code", "CONFIG_PARSE_ERROR")
        details = kwargs.pop("details", {})
        details["parse_error"] = parse_error
        super().__init__(message, config_path, **kwargs)


class ConfigValidationError(ConfigError):
    """配置验证错误"""

    def __init__(self, config_path: str, validation_errors: list, **kwargs):
        message = f"配置验证失败: {config_path}"
        kwargs.setdefault("error_code", "CONFIG_VALIDATION_ERROR")
        details = kwargs.pop("details", {})
        details["validation_errors"] = validation_errors
        super().__init__(message, config_path, **kwargs)


# ============================================================================
# 数据相关异常
# ============================================================================


class DataError(BaseProjectError):
    """数据错误基类"""

    def __init__(self, message: str, data_source: str = None, **kwargs):
        error_code = kwargs.pop("error_code", "DATA_ERROR")
        details = kwargs.pop("details", {})
        if data_source:
            details["data_source"] = data_source
        super().__init__(message, error_code, details)


class DataLoadError(DataError):
    """数据加载错误"""

    def __init__(self, data_path: str, load_error: str, **kwargs):
        message = f"数据加载失败: {data_path} - {load_error}"
        kwargs.setdefault("error_code", "DATA_LOAD_ERROR")
        details = kwargs.pop("details", {})
        details["load_error"] = load_error
        super().__init__(message, data_path, **kwargs)


class DataValidationError(DataError):
    """数据验证错误"""

    def __init__(self, data_source: str, validation_errors: list, **kwargs):
        message = f"数据验证失败: {data_source}"
        kwargs.setdefault("error_code", "DATA_VALIDATION_ERROR")
        details = kwargs.pop("details", {})
        details["validation_errors"] = validation_errors
        super().__init__(message, data_source, **kwargs)


class DataTransformationError(DataError):
    """数据转换错误"""

    def __init__(self, transformation_type: str, error_message: str, **kwargs):
        message = f"数据转换失败 ({transformation_type}): {error_message}"
        kwargs.setdefault("error_code", "DATA_TRANSFORMATION_ERROR")
        details = kwargs.pop("details", {})
        details["transformation_type"] = transformation_type
        super().__init__(message, **kwargs)


class MissingDataError(DataError):
    """数据缺失错误"""

    def __init__(self, data_source: str, missing_columns: list, **kwargs):
        message = f"数据缺失: {data_source} - 缺失列: {missing_columns}"
        kwargs.setdefault("error_code", "MISSING_DATA_ERROR")
        details = kwargs.pop("details", {})
        details["missing_columns"] = missing_columns
        super().__init__(message, data_source, **kwargs)


class OutOfMemoryError(DataError):
    """内存不足错误"""

    def __init__(self, operation: str, memory_required: str = None, **kwargs):
        message = f"内存不足: {operation}"
        if memory_required:
            message += f" (需要: {memory_required})"
        kwargs.setdefault("error_code", "OUT_OF_MEMORY_ERROR")
        details = kwargs.pop("details", {})
        details["operation"] = operation
        if memory_required:
            details["memory_required"] = memory_required
        super().__init__(message, **kwargs)


# ============================================================================
# 特征工程相关异常
# ============================================================================


class FeatureEngineeringError(BaseProjectError):
    """特征工程错误"""

    def __init__(self, message: str, feature_type: str = None, **kwargs):
        error_code = kwargs.pop("error_code", "FEATURE_ENGINEERING_ERROR")
        details = kwargs.pop("details", {})
        if feature_type:
            details["feature_type"] = feature_type
        super().__init__(message, error_code, details)


class FeatureExtractionError(FeatureEngineeringError):
    """特征提取错误"""

    def __init__(self, extraction_method: str, error_message: str, **kwargs):
        message = f"特征提取失败 ({extraction_method}): {error_message}"
        kwargs.setdefault("error_code", "FEATURE_EXTRACTION_ERROR")
        details = kwargs.pop("details", {})
        details["extraction_method"] = extraction_method
        super().__init__(message, **kwargs)


class FeatureSelectionError(FeatureEngineeringError):
    """特征选择错误"""

    def __init__(self, selection_method: str, error_message: str, **kwargs):
        message = f"特征选择失败 ({selection_method}): {error_message}"
        kwargs.setdefault("error_code", "FEATURE_SELECTION_ERROR")
        details = kwargs.pop("details", {})
        details["selection_method"] = selection_method
        super().__init__(message, **kwargs)


# ============================================================================
# 模型相关异常
# ============================================================================


class ModelError(BaseProjectError):
    """模型错误基类"""

    def __init__(self, message: str, model_name: str = None, **kwargs):
        error_code = kwargs.pop("error_code", "MODEL_ERROR")
        details = kwargs.pop("details", {})
        if model_name:
            details["model_name"] = model_name
        super().__init__(message, error_code, details)


class ModelLoadError(ModelError):
    """模型加载错误"""

    def __init__(self, model_path: str, load_error: str, **kwargs):
        message = f"模型加载失败: {model_path} - {load_error}"
        kwargs.setdefault("error_code", "MODEL_LOAD_ERROR")
        details = kwargs.pop("details", {})
        details["model_path"] = model_path
        details["load_error"] = load_error
        super().__init__(message, **kwargs)


class ModelSaveError(ModelError):
    """模型保存错误"""

    def __init__(self, model_path: str, save_error: str, **kwargs):
        message = f"模型保存失败: {model_path} - {save_error}"
        kwargs.setdefault("error_code", "MODEL_SAVE_ERROR")
        details = kwargs.pop("details", {})
        details["model_path"] = model_path
        details["save_error"] = save_error
        super().__init__(message, **kwargs)


class ModelTrainingError(ModelError):
    """模型训练错误"""

    def __init__(self, model_name: str, training_error: str, **kwargs):
        message = f"模型训练失败: {model_name} - {training_error}"
        kwargs.setdefault("error_code", "MODEL_TRAINING_ERROR")
        details = kwargs.pop("details", {})
        details["training_error"] = training_error
        super().__init__(message, model_name, **kwargs)


class ModelPredictionError(ModelError):
    """模型预测错误"""

    def __init__(self, model_name: str, prediction_error: str, **kwargs):
        message = f"模型预测失败: {model_name} - {prediction_error}"
        kwargs.setdefault("error_code", "MODEL_PREDICTION_ERROR")
        details = kwargs.pop("details", {})
        details["prediction_error"] = prediction_error
        super().__init__(message, model_name, **kwargs)


class ModelValidationError(ModelError):
    """模型验证错误"""

    def __init__(self, model_name: str, validation_error: str, **kwargs):
        message = f"模型验证失败: {model_name} - {validation_error}"
        kwargs.setdefault("error_code", "MODEL_VALIDATION_ERROR")
        details = kwargs.pop("details", {})
        details["validation_error"] = validation_error
        super().__init__(message, model_name, **kwargs)


class HyperparameterError(ModelError):
    """超参数错误"""

    def __init__(self, model_name: str, param_name: str, param_value, **kwargs):
        message = f"无效的超参数: {model_name} - {param_name}={param_value}"
        kwargs.setdefault("error_code", "HYPERPARAMETER_ERROR")
        details = kwargs.pop("details", {})
        details["param_name"] = param_name
        details["param_value"] = param_value
        super().__init__(message, model_name, **kwargs)


# ============================================================================
# 预测相关异常
# ============================================================================


class PredictionError(BaseProjectError):
    """预测错误基类"""

    def __init__(self, message: str, prediction_type: str = None, **kwargs):
        error_code = kwargs.pop("error_code", "PREDICTION_ERROR")
        details = kwargs.pop("details", {})
        if prediction_type:
            details["prediction_type"] = prediction_type
        super().__init__(message, error_code, details)


class ForecastError(PredictionError):
    """预测错误"""

    def __init__(self, model_name: str, forecast_error: str, **kwargs):
        message = f"预测失败: {model_name} - {forecast_error}"
        kwargs.setdefault("error_code", "FORECAST_ERROR")
        details = kwargs.pop("details", {})
        details["forecast_error"] = forecast_error
        super().__init__(message, model_name, **kwargs)


class ValidationError(PredictionError):
    """验证错误"""

    def __init__(self, validation_type: str, error_message: str, **kwargs):
        message = f"验证失败 ({validation_type}): {error_message}"
        kwargs.setdefault("error_code", "VALIDATION_ERROR")
        details = kwargs.pop("details", {})
        details["validation_type"] = validation_type
        super().__init__(message, **kwargs)


class FusionError(PredictionError):
    """模型融合错误"""

    def __init__(self, fusion_method: str, error_message: str, **kwargs):
        message = f"模型融合失败 ({fusion_method}): {error_message}"
        kwargs.setdefault("error_code", "FUSION_ERROR")
        details = kwargs.pop("details", {})
        details["fusion_method"] = fusion_method
        super().__init__(message, **kwargs)


class ScenarioClusteringError(PredictionError):
    """场景聚类错误"""

    def __init__(self, clustering_method: str, error_message: str, **kwargs):
        message = f"场景聚类失败 ({clustering_method}): {error_message}"
        kwargs.setdefault("error_code", "SCENARIO_CLUSTERING_ERROR")
        details = kwargs.pop("details", {})
        details["clustering_method"] = clustering_method
        super().__init__(message, **kwargs)


# ============================================================================
# 优化相关异常
# ============================================================================


class OptimizationError(BaseProjectError):
    """优化错误基类"""

    def __init__(self, message: str, solver_name: str = None, **kwargs):
        error_code = kwargs.pop("error_code", "OPTIMIZATION_ERROR")
        details = kwargs.pop("details", {})
        if solver_name:
            details["solver_name"] = solver_name
        super().__init__(message, error_code, details)


class SolverError(OptimizationError):
    """求解器错误"""

    def __init__(self, solver_name: str, solver_error: str, **kwargs):
        message = f"求解器失败: {solver_name} - {solver_error}"
        kwargs.setdefault("error_code", "SOLVER_ERROR")
        details = kwargs.pop("details", {})
        details["solver_error"] = solver_error
        super().__init__(message, solver_name, **kwargs)


class InfeasibleSolutionError(OptimizationError):
    """无可行解错误"""

    def __init__(self, problem_type: str, constraint_violations: list = None, **kwargs):
        message = f"优化问题无可行解: {problem_type}"
        kwargs.setdefault("error_code", "INFEASIBLE_SOLUTION_ERROR")
        details = kwargs.pop("details", {})
        details["problem_type"] = problem_type
        if constraint_violations:
            details["constraint_violations"] = constraint_violations
        super().__init__(message, **kwargs)


class UnboundedSolutionError(OptimizationError):
    """无界解错误"""

    def __init__(self, problem_type: str, **kwargs):
        message = f"优化问题无界: {problem_type}"
        kwargs.setdefault("error_code", "UNBOUNDED_SOLUTION_ERROR")
        details = kwargs.pop("details", {})
        details["problem_type"] = problem_type
        super().__init__(message, **kwargs)


class TimeoutError(OptimizationError):
    """求解超时错误"""

    def __init__(self, solver_name: str, time_limit: int, **kwargs):
        message = f"求解超时: {solver_name} (限制: {time_limit}秒)"
        kwargs.setdefault("error_code", "TIMEOUT_ERROR")
        details = kwargs.pop("details", {})
        details["time_limit"] = time_limit
        super().__init__(message, solver_name, **kwargs)


# ============================================================================
# 管道和流程相关异常
# ============================================================================


class PipelineError(BaseProjectError):
    """管道错误基类"""

    def __init__(self, message: str, pipeline_stage: str = None, **kwargs):
        error_code = kwargs.pop("error_code", "PIPELINE_ERROR")
        details = kwargs.pop("details", {})
        if pipeline_stage:
            details["pipeline_stage"] = pipeline_stage
        super().__init__(message, error_code, details)


class ProcessingError(PipelineError):
    """处理错误"""

    def __init__(self, processing_type: str, error_message: str, **kwargs):
        message = f"处理失败 ({processing_type}): {error_message}"
        kwargs.setdefault("error_code", "PROCESSING_ERROR")
        details = kwargs.pop("details", {})
        details["processing_type"] = processing_type
        super().__init__(message, **kwargs)


class SerializationError(PipelineError):
    """序列化错误"""

    def __init__(self, object_type: str, error_message: str, **kwargs):
        message = f"序列化失败 ({object_type}): {error_message}"
        kwargs.setdefault("error_code", "SERIALIZATION_ERROR")
        details = kwargs.pop("details", {})
        details["object_type"] = object_type
        super().__init__(message, **kwargs)


class DeserializationError(PipelineError):
    """反序列化错误"""

    def __init__(self, object_type: str, error_message: str, **kwargs):
        message = f"反序列化失败 ({object_type}): {error_message}"
        kwargs.setdefault("error_code", "DESERIALIZATION_ERROR")
        details = kwargs.pop("details", {})
        details["object_type"] = object_type
        super().__init__(message, **kwargs)


# ============================================================================
# 接口和通信相关异常
# ============================================================================


class InterfaceError(BaseProjectError):
    """接口错误基类"""

    def __init__(self, message: str, interface_type: str = None, **kwargs):
        error_code = kwargs.pop("error_code", "INTERFACE_ERROR")
        details = kwargs.pop("details", {})
        if interface_type:
            details["interface_type"] = interface_type
        super().__init__(message, error_code, details)


class APIConnectionError(InterfaceError):
    """API连接错误"""

    def __init__(self, endpoint: str, connection_error: str, **kwargs):
        message = f"API连接失败: {endpoint} - {connection_error}"
        kwargs.setdefault("error_code", "API_CONNECTION_ERROR")
        details = kwargs.pop("details", {})
        details["endpoint"] = endpoint
        details["connection_error"] = connection_error
        super().__init__(message, **kwargs)


class APIResponseError(InterfaceError):
    """API响应错误"""

    def __init__(
        self, endpoint: str, status_code: int, response_body: str = None, **kwargs
    ):
        message = f"API响应错误: {endpoint} - 状态码: {status_code}"
        kwargs.setdefault("error_code", "API_RESPONSE_ERROR")
        details = kwargs.pop("details", {})
        details["endpoint"] = endpoint
        details["status_code"] = status_code
        if response_body:
            details["response_body"] = response_body
        super().__init__(message, **kwargs)


class DatabaseError(InterfaceError):
    """数据库错误"""

    def __init__(self, database_type: str, error_message: str, **kwargs):
        message = f"数据库操作失败 ({database_type}): {error_message}"
        kwargs.setdefault("error_code", "DATABASE_ERROR")
        details = kwargs.pop("details", {})
        details["database_type"] = database_type
        super().__init__(message, **kwargs)


class KafkaError(InterfaceError):
    """Kafka错误"""

    def __init__(self, kafka_operation: str, error_message: str, **kwargs):
        message = f"Kafka操作失败 ({kafka_operation}): {error_message}"
        kwargs.setdefault("error_code", "KAFKA_ERROR")
        details = kwargs.pop("details", {})
        details["kafka_operation"] = kafka_operation
        super().__init__(message, **kwargs)


# ============================================================================
# 系统级异常
# ============================================================================


class SystemError(BaseProjectError):
    """系统错误基类"""

    def __init__(self, message: str, component: str = None, **kwargs):
        error_code = kwargs.pop("error_code", "SYSTEM_ERROR")
        details = kwargs.pop("details", {})
        if component:
            details["component"] = component
        super().__init__(message, error_code, details)


class ResourceUnavailableError(SystemError):
    """资源不可用错误"""

    def __init__(self, resource_type: str, resource_name: str, **kwargs):
        message = f"资源不可用: {resource_type} - {resource_name}"
        kwargs.setdefault("error_code", "RESOURCE_UNAVAILABLE_ERROR")
        details = kwargs.pop("details", {})
        details["resource_type"] = resource_type
        details["resource_name"] = resource_name
        super().__init__(message, **kwargs)


class DependencyError(SystemError):
    """依赖错误"""

    def __init__(self, dependency_name: str, dependency_version: str = None, **kwargs):
        message = f"依赖错误: {dependency_name}"
        if dependency_version:
            message += f" (版本: {dependency_version})"
        kwargs.setdefault("error_code", "DEPENDENCY_ERROR")
        details = kwargs.pop("details", {})
        details["dependency_name"] = dependency_name
        if dependency_version:
            details["dependency_version"] = dependency_version
        super().__init__(message, **kwargs)


class PermissionError(SystemError):
    """权限错误"""

    def __init__(self, operation: str, path: str = None, **kwargs):
        message = f"权限不足: {operation}"
        if path:
            message += f" (路径: {path})"
        kwargs.setdefault("error_code", "PERMISSION_ERROR")
        details = kwargs.pop("details", {})
        details["operation"] = operation
        if path:
            details["path"] = path
        super().__init__(message, **kwargs)


# ============================================================================
# 业务逻辑异常
# ============================================================================


class BusinessLogicError(BaseProjectError):
    """业务逻辑错误基类"""

    def __init__(self, message: str, business_rule: str = None, **kwargs):
        error_code = kwargs.pop("error_code", "BUSINESS_LOGIC_ERROR")
        details = kwargs.pop("details", {})
        if business_rule:
            details["business_rule"] = business_rule
        super().__init__(message, error_code, details)


class ConstraintViolationError(BusinessLogicError):
    """约束违反错误"""

    def __init__(self, constraint_name: str, constraint_value, actual_value, **kwargs):
        message = f"约束违反: {constraint_name} (限制: {constraint_value}, 实际: {actual_value})"
        kwargs.setdefault("error_code", "CONSTRAINT_VIOLATION_ERROR")
        details = kwargs.pop("details", {})
        details["constraint_name"] = constraint_name
        details["constraint_value"] = constraint_value
        details["actual_value"] = actual_value
        super().__init__(message, **kwargs)


class StateError(BusinessLogicError):
    """状态错误"""

    def __init__(
        self, current_state: str, expected_state: str, operation: str, **kwargs
    ):
        message = f"状态错误: 当前状态 {current_state} 无法执行 {operation} (期望状态: {expected_state})"
        kwargs.setdefault("error_code", "STATE_ERROR")
        details = kwargs.pop("details", {})
        details["current_state"] = current_state
        details["expected_state"] = expected_state
        details["operation"] = operation
        super().__init__(message, **kwargs)


# ============================================================================
# 工具函数
# ============================================================================


def handle_exception(func):
    """异常处理装饰器"""
    from functools import wraps
    from ..core.logger import get_logger

    logger = get_logger(__name__)

    @wraps(func)
    def wrapper(*args, **kwargs):
        try:
            return func(*args, **kwargs)
        except BaseProjectError as e:
            # 已知的自定义异常，直接抛出
            raise
        except Exception as e:
            # 未知异常，包装为系统异常
            logger.error(f"未处理的异常: {type(e).__name__}: {str(e)}")
            raise SystemError(
                message=f"未处理的异常: {str(e)}",
                error_code="UNHANDLED_EXCEPTION",
                details={
                    "exception_type": type(e).__name__,
                    "exception_message": str(e),
                    "function": func.__name__,
                },
            )

    return wrapper


def exception_to_dict(exception: Exception) -> dict:
    """将异常转换为字典格式"""
    if isinstance(exception, BaseProjectError):
        return exception.to_dict()
    else:
        return {
            "error_code": "UNKNOWN_ERROR",
            "message": str(exception),
            "details": {
                "exception_type": type(exception).__name__,
                "exception_message": str(exception),
            },
        }


def create_error_response(exception: Exception, status_code: int = 500) -> dict:
    """创建错误响应"""
    return {
        "success": False,
        "error": exception_to_dict(exception),
        "timestamp": __import__("datetime").datetime.now().isoformat(),
        "status_code": status_code,
    }


# 导出所有异常类
__all__ = [
    # 基础异常
    "BaseProjectError",
    # 配置相关
    "ConfigError",
    "ConfigFileNotFoundError",
    "ConfigParseError",
    "ConfigValidationError",
    # 数据相关
    "DataError",
    "DataLoadError",
    "DataValidationError",
    "DataTransformationError",
    "MissingDataError",
    "OutOfMemoryError",
    # 特征工程相关
    "FeatureEngineeringError",
    "FeatureExtractionError",
    "FeatureSelectionError",
    # 模型相关
    "ModelError",
    "ModelLoadError",
    "ModelSaveError",
    "ModelTrainingError",
    "ModelPredictionError",
    "ModelValidationError",
    "HyperparameterError",
    # 预测相关
    "PredictionError",
    "ForecastError",
    "ValidationError",
    "FusionError",
    "ScenarioClusteringError",
    # 优化相关
    "OptimizationError",
    "SolverError",
    "InfeasibleSolutionError",
    "UnboundedSolutionError",
    "TimeoutError",
    # 管道相关
    "PipelineError",
    "ProcessingError",
    "SerializationError",
    "DeserializationError",
    # 接口相关
    "InterfaceError",
    "APIConnectionError",
    "APIResponseError",
    "DatabaseError",
    "KafkaError",
    # 系统相关
    "SystemError",
    "ResourceUnavailableError",
    "DependencyError",
    "PermissionError",
    # 业务逻辑相关
    "BusinessLogicError",
    "ConstraintViolationError",
    "StateError",
    # 工具函数
    "handle_exception",
    "exception_to_dict",
    "create_error_response",
]
