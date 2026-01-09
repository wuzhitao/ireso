"""
主测试文件
运行所有测试或特定模块的测试
"""

import sys
import os
import pytest
import warnings
from pathlib import Path

# 添加项目根目录到 Python 路径
project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root))


def run_all_tests():
    """运行所有测试"""
    print("=" * 80)
    print("开始运行所有测试")
    print("=" * 80)

    # 忽略特定警告
    warnings.filterwarnings("ignore", category=UserWarning)
    warnings.filterwarnings("ignore", category=FutureWarning)
    warnings.filterwarnings("ignore", category=DeprecationWarning)

    # 运行 pytest
    pytest_args = [
        "-v",  # 详细输出
        "--tb=short",  # 简短的错误回溯
        "--disable-warnings",  # 禁用警告显示
        "-x",  # 遇到第一个错误时停止
        "--color=yes",  # 彩色输出
    ]

    result = pytest.main(pytest_args)

    print("=" * 80)
    print("测试完成")
    print("=" * 80)

    return result


def run_factory_tests():
    """运行工厂模块测试"""
    print("=" * 80)
    print("开始运行 Factory 模块测试")
    print("=" * 80)

    test_path = os.path.join(project_root, "tests", "test_core", "test_factory.py")

    pytest_args = ["-v", "--tb=short", "--disable-warnings", test_path]

    result = pytest.main(pytest_args)

    print("=" * 80)
    print("Factory 模块测试完成")
    print("=" * 80)

    return result


def run_ensemble_tests():
    """运行集成模块测试"""
    print("=" * 80)
    print("开始运行 Ensemble 模块测试")
    print("=" * 80)

    test_path = os.path.join(project_root, "tests", "test_ensemble")

    pytest_args = ["-v", "--tb=short", "--disable-warnings", test_path]

    result = pytest.main(pytest_args)

    print("=" * 80)
    print("Ensemble 模块测试完成")
    print("=" * 80)

    return result


def run_factory_ensemble_integration_tests():
    """运行 Factory 和 Ensemble 集成测试"""
    print("=" * 80)
    print("开始运行 Factory-Ensemble 集成测试")
    print("=" * 80)

    test_path = os.path.join(
        project_root, "tests", "test_ensemble", "test_with_factory.py"
    )

    pytest_args = ["-v", "--tb=short", "--disable-warnings", "-x", test_path]

    result = pytest.main(pytest_args)

    print("=" * 80)
    print("Factory-Ensemble 集成测试完成")
    print("=" * 80)

    return result


def run_core_tests():
    """运行核心模块测试"""
    print("=" * 80)
    print("开始运行 Core 模块测试")
    print("=" * 80)

    test_path = os.path.join(project_root, "tests", "test_core")

    pytest_args = ["-v", "--tb=short", "--disable-warnings", test_path]

    result = pytest.main(pytest_args)

    print("=" * 80)
    print("Core 模块测试完成")
    print("=" * 80)

    return result


def run_smoke_tests():
    """运行冒烟测试（快速验证基本功能）"""
    print("=" * 80)
    print("开始运行冒烟测试")
    print("=" * 80)

    smoke_tests = [
        # 测试工厂基本功能
        "tests/test_core/test_factory.py::TestFactoryFunctions::test_create_predictor",
        "tests/test_core/test_factory.py::TestFactoryFunctions::test_get_available_predictors",
        # 测试集成基本功能
        "tests/test_ensemble/test_with_factory.py::TestEnsembleWithFactory::test_create_ensemble_with_factory_models",
        # 测试基础预测器
        "tests/test_base.py::TestBasePredictor::test_initialization",
    ]

    pytest_args = [
        "-v",
        "--tb=short",
        "--disable-warnings",
        "--maxfail=1",
    ] + smoke_tests

    result = pytest.main(pytest_args)

    print("=" * 80)
    print("冒烟测试完成")
    print("=" * 80)

    return result


def run_performance_tests():
    """运行性能测试"""
    print("=" * 80)
    print("开始运行性能测试")
    print("=" * 80)

    performance_tests = [
        "tests/test_core/test_factory.py::TestFactoryPerformance",
        "tests/test_ensemble/test_with_factory.py::TestEnsembleFactoryCombination::test_performance_with_factory",
    ]

    pytest_args = [
        "-v",
        "--tb=short",
        "--disable-warnings",
        "--benchmark-enable",  # 启用性能基准测试
        "--benchmark-min-time=0.1",  # 最小运行时间
    ] + performance_tests

    result = pytest.main(pytest_args)

    print("=" * 80)
    print("性能测试完成")
    print("=" * 80)

    return result


def generate_test_report():
    """生成测试报告"""
    print("=" * 80)
    print("生成测试报告")
    print("=" * 80)

    report_dir = os.path.join(project_root, "test_reports")
    os.makedirs(report_dir, exist_ok=True)

    pytest_args = [
        "-v",
        "--tb=short",
        "--disable-warnings",
        f"--html={report_dir}/report.html",  # HTML 报告
        f"--junitxml={report_dir}/report.xml",  # JUnit XML 报告
        "--self-contained-html",  # 独立的 HTML 文件
    ]

    result = pytest.main(pytest_args)

    print(f"测试报告已生成到: {report_dir}")
    print("=" * 80)

    return result


def run_coverage():
    """运行覆盖率测试"""
    print("=" * 80)
    print("运行覆盖率测试")
    print("=" * 80)

    pytest_args = [
        "-v",
        "--tb=short",
        "--disable-warnings",
        "--cov=src",  # 测量 src 目录的覆盖率
        "--cov-report=term",  # 终端输出
        "--cov-report=html",  # HTML 报告
        "--cov-report=xml",  # XML 报告
    ]

    result = pytest.main(pytest_args)

    print("=" * 80)
    print("覆盖率测试完成")
    print("=" * 80)

    return result


def test_imports():
    """测试所有关键模块是否可以导入"""
    print("=" * 80)
    print("测试模块导入")
    print("=" * 80)

    modules_to_test = [
        (
            "src.core.factory",
            ["create_predictor", "register_predictor", "FactoryError"],
        ),
        ("src.ensemble", ["create_ensemble", "WeightedAverageEnsemble"]),
        ("src.base_predictor", ["BasePredictor"]),
        ("src.core.config", ["ConfigManager"]),
        ("src.core.logger", ["get_logger"]),
        ("src.core.utils", ["time_execution"]),
    ]

    all_passed = True

    for module_path, expected_attrs in modules_to_test:
        try:
            module = __import__(module_path, fromlist=expected_attrs)
            for attr in expected_attrs:
                if not hasattr(module, attr):
                    print(f"❌ {module_path} 缺少属性: {attr}")
                    all_passed = False
                else:
                    print(f"✅ {module_path}.{attr}")
        except ImportError as e:
            print(f"❌ 无法导入模块 {module_path}: {e}")
            all_passed = False

    print("=" * 80)
    if all_passed:
        print("✅ 所有模块导入测试通过")
    else:
        print("❌ 模块导入测试失败")
    print("=" * 80)

    return 0 if all_passed else 1


def main():
    """主函数"""
    import argparse

    parser = argparse.ArgumentParser(description="运行测试套件")

    parser.add_argument("--all", action="store_true", help="运行所有测试")

    parser.add_argument("--factory", action="store_true", help="运行 Factory 模块测试")

    parser.add_argument(
        "--ensemble", action="store_true", help="运行 Ensemble 模块测试"
    )

    parser.add_argument(
        "--integration", action="store_true", help="运行 Factory-Ensemble 集成测试"
    )

    parser.add_argument("--core", action="store_true", help="运行 Core 模块测试")

    parser.add_argument("--smoke", action="store_true", help="运行冒烟测试")

    parser.add_argument("--performance", action="store_true", help="运行性能测试")

    parser.add_argument("--coverage", action="store_true", help="运行覆盖率测试")

    parser.add_argument("--report", action="store_true", help="生成测试报告")

    parser.add_argument("--imports", action="store_true", help="测试模块导入")

    parser.add_argument("--list", action="store_true", help="列出所有测试用例")

    args = parser.parse_args()

    # 如果没有指定任何参数，默认运行所有测试
    if not any(vars(args).values()):
        args.all = True

    results = []

    if args.list:
        print("列出所有测试用例:")
        pytest.main(["--collect-only", "-q"])
        return 0

    if args.imports:
        results.append(test_imports())

    if args.smoke:
        results.append(run_smoke_tests())

    if args.factory:
        results.append(run_factory_tests())

    if args.ensemble:
        results.append(run_ensemble_tests())

    if args.integration:
        results.append(run_factory_ensemble_integration_tests())

    if args.core:
        results.append(run_core_tests())

    if args.performance:
        results.append(run_performance_tests())

    if args.coverage:
        results.append(run_coverage())

    if args.report:
        results.append(generate_test_report())

    if args.all:
        # 按顺序运行关键测试
        results.append(test_imports())
        results.append(run_smoke_tests())
        results.append(run_factory_tests())
        results.append(run_ensemble_tests())
        results.append(run_factory_ensemble_integration_tests())
        results.append(run_core_tests())

    # 检查是否有失败的测试
    if any(r != 0 for r in results):
        print("\n" + "!" * 80)
        print("警告：部分测试失败")
        print("!" * 80)
        return 1
    else:
        print("\n" + "✓" * 80)
        print("所有测试通过！")
        print("✓" * 80)
        return 0


if __name__ == "__main__":
    exit_code = main()
    sys.exit(exit_code)
