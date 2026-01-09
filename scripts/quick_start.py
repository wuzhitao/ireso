#!/usr/bin/env python3
"""
快速启动脚本 - 生成和使用15分钟间隔历史样本数据
"""

import argparse
import sys
from pathlib import Path

# 添加项目根目录到路径
sys.path.insert(0, str(Path(__file__).parent.parent))

from scripts.data_generator import TimeSeriesDataGenerator, main as generate_data
from src.data_processing.advanced_data_loader import AdvancedDataLoader


def generate_sample_data(days: int = 30, interval: int = 15):
    """生成示例数据"""
    print(f"\n{'='*60}")
    print(f"生成 {days} 天，{interval} 分钟间隔的样本数据")
    print(f"{'='*60}")

    generator = TimeSeriesDataGenerator(
        start_date="2023-01-01", days=days, interval_minutes=interval
    )

    data = generator.generate_all_data()

    print(f"\n数据生成完成:")
    for data_type, df in data.items():
        if data_type == "merged":
            print(f"  {data_type}: {df.shape[0]} 行, {df.shape[1]} 列")
        else:
            col = (
                "load_mw"
                if data_type == "load"
                else "pv_mw" if data_type == "pv" else "price_yuan_per_mwh"
            )
            print(
                f"  {data_type}: {df[col].min():.2f} - {df[col].max():.2f} (平均值: {df[col].mean():.2f})"
            )

    return data


def test_data_loading(days: int = 7, forecast_hours: int = 48):
    """测试数据加载和预处理"""
    print(f"\n{'='*60}")
    print(f"测试数据加载和预处理")
    print(f"回看天数: {days}，预测小时数: {forecast_hours}")
    print(f"{'='*60}")

    loader = AdvancedDataLoader(interval_minutes=15)

    # 测试单变量数据加载
    print("\n1. 单变量数据加载:")
    for data_type in ["load", "pv", "price"]:
        df = loader.load_15min_data(data_type, days=days)
        col = (
            "load_mw"
            if data_type == "load"
            else "pv_mw" if data_type == "pv" else "price_yuan_per_mwh"
        )
        print(
            f"  {data_type}: {df.shape[0]} 个数据点，范围: {df[col].min():.2f} - {df[col].max():.2f}"
        )

    # 测试多变量数据集
    print(f"\n2. 多变量时序数据集 (用于{forecast_hours}小时预测):")
    dataset = loader.load_multivariate_dataset(
        lookback_days=days, forecast_hours=forecast_hours
    )

    print(f"  X_train 形状: {dataset['X_train'].shape}")
    print(f"  y_train 形状: {dataset['y_train'].shape}")
    print(f"  特征数量: {len(dataset['feature_names'])}")
    print(f"  回看点数: {dataset['lookback_points']} (约 {days} 天)")
    print(f"  预测点数: {dataset['forecast_points']} (约 {forecast_hours} 小时)")

    return dataset


def create_forecast_dataset(forecast_hours: int = 48):
    """创建预测数据集"""
    print(f"\n{'='*60}")
    print(f"创建 {forecast_hours} 小时预测数据集")
    print(f"{'='*60}")

    loader = AdvancedDataLoader(interval_minutes=15)

    results = {}
    for data_type in ["load", "pv", "price"]:
        print(f"\n处理 {data_type} 数据:")
        X, y = loader.prepare_forecast_data(data_type, forecast_hours)
        results[data_type] = {"X": X, "y": y}

        print(f"  特征形状: {X.shape}")
        print(f"  目标形状: {y.shape}")
        print(f"  特征列数: {len(X.columns)}")
        print(f"  前5个特征: {list(X.columns[:5])}")

    return results


def analyze_data_characteristics():
    """分析数据特征"""
    print(f"\n{'='*60}")
    print("分析数据特征")
    print(f"{'='*60}")

    loader = AdvancedDataLoader(interval_minutes=15)

    for data_type in ["load", "pv", "price"]:
        print(f"\n{data_type.upper()} 数据特征:")
        df = loader.load_15min_data(data_type, days=7)

        col = (
            "load_mw"
            if data_type == "load"
            else "pv_mw" if data_type == "pv" else "price_yuan_per_mwh"
        )

        print(f"  数据点总数: {len(df)}")
        print(f"  时间范围: {df.index[0]} 到 {df.index[-1]}")
        print(f"  时间间隔: {df.index[1] - df.index[0]}")
        print(f"  统计信息:")
        print(f"    最小值: {df[col].min():.2f}")
        print(f"    最大值: {df[col].max():.2f}")
        print(f"    平均值: {df[col].mean():.2f}")
        print(f"    标准差: {df[col].std():.2f}")
        print(f"    中位数: {df[col].median():.2f}")

        # 日周期性分析
        daily_avg = df.groupby(df.index.hour)[col].mean()
        peak_hour = daily_avg.idxmax()
        valley_hour = daily_avg.idxmin()
        print(f"  日周期性:")
        print(f"    峰值时间: {peak_hour}:00")
        print(f"    谷值时间: {valley_hour}:00")
        print(f"    峰谷差: {daily_avg.max() - daily_avg.min():.2f}")


def main():
    """主函数"""
    parser = argparse.ArgumentParser(description="15分钟间隔历史样本数据快速启动")

    parser.add_argument("--generate", action="store_true", help="生成示例数据")
    parser.add_argument("--days", type=int, default=30, help="生成天数")
    parser.add_argument("--interval", type=int, default=15, help="时间间隔（分钟）")
    parser.add_argument("--test-load", action="store_true", help="测试数据加载")
    parser.add_argument("--forecast-hours", type=int, default=48, help="预测小时数")
    parser.add_argument("--analyze", action="store_true", help="分析数据特征")
    parser.add_argument("--all", action="store_true", help="执行所有步骤")

    args = parser.parse_args()

    if args.all or args.generate:
        generate_sample_data(days=args.days, interval=args.interval)

    if args.all or args.test_load:
        test_data_loading(days=7, forecast_hours=args.forecast_hours)

    if args.all or args.analyze:
        analyze_data_characteristics()

    if not any([args.generate, args.test_load, args.analyze, args.all]):
        print("请指定要执行的操作，或使用 --all 执行所有步骤")
        print("示例:")
        print("  python quick_start.py --generate --days 30")
        print("  python quick_start.py --test-load --forecast-hours 48")
        print("  python quick_start.py --all")


if __name__ == "__main__":
    main()
