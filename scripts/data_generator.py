#!/usr/bin/env python3
"""
15分钟间隔历史样本数据生成器
用于生成负荷、光伏、电价多变量时序数据
"""

import numpy as np
import pandas as pd
from datetime import datetime, timedelta
import argparse
import os
from pathlib import Path
import json
from typing import Dict, List, Tuple, Optional
import matplotlib.pyplot as plt
import chinese_calendar


class TimeSeriesDataGenerator:
    """15分钟间隔时间序列数据生成器"""

    def __init__(
        self, start_date: str = "2023-01-01", days: int = 30, interval_minutes: int = 15
    ):
        """
        初始化数据生成器

        Args:
            start_date: 开始日期 (YYYY-MM-DD)
            days: 生成天数
            interval_minutes: 时间间隔（分钟）
        """
        self.start_date = datetime.strptime(start_date, "%Y-%m-%d")
        self.days = days
        self.interval_minutes = interval_minutes

        # 计算总数据点数
        self.points_per_day = 24 * 60 // interval_minutes
        self.total_points = self.points_per_day * days

        # 生成时间索引
        self.timestamps = self._generate_timestamps()

        # 随机种子确保可重复性
        np.random.seed(42)

    def _generate_timestamps(self) -> pd.DatetimeIndex:
        """生成时间戳序列"""
        timestamps = []
        current_time = self.start_date

        for _ in range(self.total_points):
            timestamps.append(current_time)
            current_time += timedelta(minutes=self.interval_minutes)

        return pd.DatetimeIndex(timestamps)

    def generate_load_data(self) -> pd.DataFrame:
        """
        生成负荷数据

        特征：
        1. 基础负荷（日周期性）
        2. 工作日/周末差异
        3. 季节趋势
        4. 随机波动
        5. 特殊事件（节假日）
        """
        print(f"生成负荷数据，共{self.days}天，{self.total_points}个数据点...")

        load_data = np.zeros(self.total_points)

        # 基础负荷（MW）
        base_load = 50.0

        # 日周期性参数（15分钟粒度）
        daily_pattern = np.zeros(self.points_per_day)
        for i in range(self.points_per_day):
            hour = i * self.interval_minutes / 60.0

            # 日负荷曲线：低谷在凌晨，高峰在白天
            if hour < 6:
                # 凌晨低谷
                pattern = 0.7 + 0.1 * np.sin(2 * np.pi * hour / 24)
            elif hour < 10:
                # 早晨上升
                pattern = 0.8 + 0.3 * ((hour - 6) / 4)
            elif hour < 14:
                # 上午高峰
                pattern = 1.1 + 0.1 * np.sin(2 * np.pi * (hour - 10) / 8)
            elif hour < 18:
                # 下午平稳
                pattern = 1.0 + 0.05 * np.cos(2 * np.pi * (hour - 14) / 8)
            elif hour < 22:
                # 晚间高峰
                pattern = 1.2 - 0.2 * ((hour - 18) / 4)
            else:
                # 夜间下降
                pattern = 0.8 - 0.1 * ((hour - 22) / 2)

            daily_pattern[i] = pattern

        # 周周期性（工作日 vs 周末）
        weekly_pattern = np.zeros(self.days)
        for day in range(self.days):
            date = self.start_date + timedelta(days=day)
            day_of_week = date.weekday()

            if day_of_week >= 5:  # 周末
                weekly_pattern[day] = 0.85  # 周末负荷降低
            else:
                weekly_pattern[day] = 1.0  # 工作日正常

        # 季节趋势（模拟冬季较高，夏季较低）
        seasonal_trend = np.zeros(self.days)
        for day in range(self.days):
            date = self.start_date + timedelta(days=day)
            month = date.month

            if month in [12, 1, 2]:  # 冬季
                seasonal_trend[day] = 1.15
            elif month in [6, 7, 8]:  # 夏季
                seasonal_trend[day] = 1.05
            else:  # 春秋季
                seasonal_trend[day] = 1.0

        # 构建完整负荷序列
        for day in range(self.days):
            day_start = day * self.points_per_day
            day_end = (day + 1) * self.points_per_day

            # 基础负荷 + 日模式 + 周模式 + 季节趋势
            day_pattern = (
                base_load * daily_pattern * weekly_pattern[day] * seasonal_trend[day]
            )

            # 添加随机波动（5%）
            noise = np.random.normal(0, 0.05 * base_load, self.points_per_day)

            # 添加特殊事件（节假日负荷降低）
            is_holiday = self._is_holiday(day)
            if is_holiday:
                holiday_factor = 0.75
            else:
                holiday_factor = 1.0

            load_data[day_start:day_end] = day_pattern * holiday_factor + noise

            # 添加一些尖峰负荷
            if day % 7 == 2:  # 每周三中午可能有尖峰
                peak_time = day_start + 40  # 10:00 (40个15分钟间隔)
                if peak_time < self.total_points:
                    load_data[peak_time] *= 1.3

        # 平滑处理
        from scipy.ndimage import gaussian_filter1d

        load_data = gaussian_filter1d(load_data, sigma=2)

        # 转换为MW单位
        load_data = load_data / 1000  # MW

        # 创建DataFrame
        df = pd.DataFrame(
            {
                "timestamp": self.timestamps,
                "load_mw": load_data,
                "day_of_week": self.timestamps.dayofweek,
                "hour": self.timestamps.hour,
                "minute": self.timestamps.minute,
                "is_weekend": (self.timestamps.dayofweek >= 5).astype(int),
                "is_holiday": [
                    self._is_holiday(d // self.points_per_day)
                    for d in range(self.total_points)
                ],
            }
        )

        # 添加滞后特征（用于预测）
        df["load_lag_96"] = df["load_mw"].shift(96)  # 24小时前
        df["load_lag_672"] = df["load_mw"].shift(672)  # 1周前

        # 添加滚动统计特征
        df["load_rolling_mean_24h"] = (
            df["load_mw"].rolling(window=96, min_periods=1).mean()
        )
        df["load_rolling_std_24h"] = (
            df["load_mw"].rolling(window=96, min_periods=1).std()
        )

        # 填充NaN值
        # df = df.fillna(method="bfill").fillna(method="ffill")
        df = df.bfill().ffill()

        print(
            f"负荷数据生成完成，范围: {df['load_mw'].min():.2f} - {df['load_mw'].max():.2f} MW"
        )

        return df

    def generate_pv_data(self) -> pd.DataFrame:
        """
        生成光伏发电数据

        特征：
        1. 日周期性（白天发电）
        2. 季节影响（夏季发电多）
        3. 天气波动
        4. 夜间为零
        """
        print(f"生成光伏数据，共{self.days}天，{self.total_points}个数据点...")

        pv_data = np.zeros(self.total_points)

        # 最大发电功率（MW）
        max_capacity = 20.0

        # 日发电曲线（15分钟粒度）
        daily_pv_pattern = np.zeros(self.points_per_day)
        for i in range(self.points_per_day):
            hour = i * self.interval_minutes / 60.0

            if hour < 6 or hour >= 18:  # 夜间
                daily_pv_pattern[i] = 0.0
            else:
                # 正弦曲线模拟太阳角度
                solar_angle = np.sin(np.pi * (hour - 6) / 12)
                daily_pv_pattern[i] = solar_angle**1.5  # 非线性转换

        # 季节因子
        seasonal_factor = np.zeros(self.days)
        for day in range(self.days):
            date = self.start_date + timedelta(days=day)
            month = date.month

            if month in [5, 6, 7, 8]:  # 夏季
                seasonal_factor[day] = 1.2
            elif month in [11, 12, 1, 2]:  # 冬季
                seasonal_factor[day] = 0.6
            else:  # 春秋季
                seasonal_factor[day] = 1.0

        # 天气影响（模拟多云/晴朗）
        weather_pattern = np.ones(self.days)
        for day in range(self.days):
            # 随机生成天气影响
            if np.random.random() < 0.1:  # 10%概率阴天
                weather_pattern[day] = 0.3 + 0.4 * np.random.random()
            elif np.random.random() < 0.2:  # 20%概率多云
                weather_pattern[day] = 0.6 + 0.3 * np.random.random()
            else:  # 70%概率晴朗
                weather_pattern[day] = 0.9 + 0.1 * np.random.random()

        # 构建完整光伏序列
        for day in range(self.days):
            day_start = day * self.points_per_day
            day_end = (day + 1) * self.points_per_day

            # 基础发电曲线
            day_pv = (
                max_capacity
                * daily_pv_pattern
                * seasonal_factor[day]
                * weather_pattern[day]
            )

            # 添加快速波动（云层移动）
            cloud_effect = np.ones(self.points_per_day)
            for i in range(0, self.points_per_day, 4):  # 每小时可能的变化
                if np.random.random() < 0.3:  # 30%概率有云遮挡
                    duration = np.random.randint(1, 5)  # 持续15-60分钟
                    intensity = 0.3 + 0.5 * np.random.random()
                    for j in range(min(duration, self.points_per_day - i)):
                        cloud_effect[i + j] = intensity

            pv_data[day_start:day_end] = day_pv * cloud_effect

            # 添加一些极端天气（雨天）
            if np.random.random() < 0.05:  # 5%概率雨天
                rain_intensity = 0.1 + 0.2 * np.random.random()
                pv_data[day_start:day_end] *= rain_intensity

        # 添加测量噪声
        noise = np.random.normal(0, 0.02 * max_capacity, self.total_points)
        pv_data = np.maximum(pv_data + noise, 0)  # 确保非负

        # 创建DataFrame
        df = pd.DataFrame(
            {
                "timestamp": self.timestamps,
                "pv_mw": pv_data,
                "hour": self.timestamps.hour,
                "minute": self.timestamps.minute,
                "is_daytime": (
                    (self.timestamps.hour >= 6) & (self.timestamps.hour < 18)
                ).astype(int),
                "solar_angle": [
                    np.sin(np.pi * (h - 6) / 12) if 6 <= h < 18 else 0
                    for h in self.timestamps.hour
                ],
            }
        )

        # 添加滞后特征
        df["pv_lag_96"] = df["pv_mw"].shift(96)  # 24小时前
        df["pv_lag_672"] = df["pv_mw"].shift(672)  # 1周前

        # 添加统计特征
        df["pv_daily_max"] = df.groupby(df["timestamp"].dt.date)["pv_mw"].transform(
            "max"
        )
        df["pv_daily_total"] = df.groupby(df["timestamp"].dt.date)["pv_mw"].transform(
            "sum"
        ) * (self.interval_minutes / 60)

        # 填充NaN值
        # df = df.fillna(method="bfill").fillna(method="ffill")
        df = df.bfill().ffill()

        print(f"光伏数据生成完成，最大功率: {df['pv_mw'].max():.2f} MW")

        return df

    def generate_price_data(self) -> pd.DataFrame:
        """
        生成电价数据

        特征：
        1. 峰谷电价
        2. 工作日/周末差异
        3. 季节影响
        4. 随机波动
        5. 尖峰电价
        """
        print(f"生成电价数据，共{self.days}天，{self.total_points}个数据点...")

        price_data = np.zeros(self.total_points)

        # 基础电价（元/MWh）
        base_price = 500.0

        # 日电价模式（15分钟粒度）
        daily_price_pattern = np.zeros(self.points_per_day)
        for i in range(self.points_per_day):
            hour = i * self.interval_minutes / 60.0

            if hour < 7:  # 深谷时段 (0:00-7:00)
                pattern = 0.4 + 0.1 * np.random.random()
            elif hour < 10:  # 平时段 (7:00-10:00)
                pattern = 0.8 + 0.1 * np.random.random()
            elif hour < 15:  # 峰时段 (10:00-15:00)
                pattern = 1.4 + 0.2 * np.random.random()
            elif hour < 18:  # 平时段 (15:00-18:00)
                pattern = 1.0 + 0.1 * np.random.random()
            elif hour < 22:  # 峰时段 (18:00-22:00)
                pattern = 1.6 + 0.2 * np.random.random()
            else:  # 谷时段 (22:00-24:00)
                pattern = 0.6 + 0.1 * np.random.random()

            daily_price_pattern[i] = pattern

        # 工作日/周末差异
        weekday_factor = np.zeros(self.days)
        for day in range(self.days):
            date = self.start_date + timedelta(days=day)
            day_of_week = date.weekday()

            if day_of_week >= 5:  # 周末
                weekday_factor[day] = 0.9  # 周末电价略低
            else:
                weekday_factor[day] = 1.0

        # 季节因子（冬季电价较高）
        seasonal_factor = np.zeros(self.days)
        for day in range(self.days):
            date = self.start_date + timedelta(days=day)
            month = date.month

            if month in [12, 1, 2]:  # 冬季
                seasonal_factor[day] = 1.2
            elif month in [6, 7, 8]:  # 夏季（空调负荷）
                seasonal_factor[day] = 1.15
            else:
                seasonal_factor[day] = 1.0

        # 市场波动
        market_volatility = np.ones(self.days)
        for day in range(self.days):
            # 模拟市场事件
            if np.random.random() < 0.05:  # 5%概率市场异常
                market_volatility[day] = 1.3 + 0.4 * np.random.random()
            elif np.random.random() < 0.1:  # 10%概率市场波动
                market_volatility[day] = 0.9 + 0.2 * np.random.random()

        # 构建完整电价序列
        for day in range(self.days):
            day_start = day * self.points_per_day
            day_end = (day + 1) * self.points_per_day

            # 基础电价曲线
            day_price = (
                base_price
                * daily_price_pattern
                * weekday_factor[day]
                * seasonal_factor[day]
                * market_volatility[day]
            )

            # 添加日内波动
            intraday_vol = np.random.normal(0, 0.05 * base_price, self.points_per_day)

            price_data[day_start:day_end] = day_price + intraday_vol

            # 添加尖峰电价（每周几次）
            if day % 3 == 0 and np.random.random() < 0.3:
                peak_time = day_start + np.random.randint(40, 60)  # 10:00-15:00之间
                if peak_time < self.total_points:
                    price_data[peak_time] *= 1.8  # 尖峰电价上浮80%

            # 添加需求响应事件
            if day % 7 == 2 and np.random.random() < 0.2:  # 周三可能有需求响应
                dr_start = day_start + 48  # 12:00
                dr_end = min(dr_start + 8, day_end)  # 持续2小时
                price_data[dr_start:dr_end] *= 2.0  # 需求响应期间电价翻倍

        # 平滑处理
        from scipy.ndimage import gaussian_filter1d

        price_data = gaussian_filter1d(price_data, sigma=3)

        # 确保非负
        price_data = np.maximum(price_data, 100)

        # 创建DataFrame
        df = pd.DataFrame(
            {
                "timestamp": self.timestamps,
                "price_yuan_per_mwh": price_data,
                "hour": self.timestamps.hour,
                "minute": self.timestamps.minute,
                "price_period": self._get_price_period(self.timestamps),
                "is_peak": self._is_peak_hour(self.timestamps).astype(int),
            }
        )

        # 添加滞后特征
        df["price_lag_96"] = df["price_yuan_per_mwh"].shift(96)  # 24小时前
        df["price_lag_672"] = df["price_yuan_per_mwh"].shift(672)  # 1周前

        # 添加统计特征
        df["price_rolling_mean_24h"] = (
            df["price_yuan_per_mwh"].rolling(window=96, min_periods=1).mean()
        )
        df["price_rolling_std_24h"] = (
            df["price_yuan_per_mwh"].rolling(window=96, min_periods=1).std()
        )

        # 添加价格差分特征
        df["price_diff_1"] = df["price_yuan_per_mwh"].diff(1)
        df["price_diff_4"] = df["price_yuan_per_mwh"].diff(4)  # 1小时变化

        # 填充NaN值
        # df = df.fillna(method="bfill").fillna(method="ffill")
        df = df.bfill().ffill()

        print(
            f"电价数据生成完成，范围: {df['price_yuan_per_mwh'].min():.2f} - {df['price_yuan_per_mwh'].max():.2f} 元/MWh"
        )

        return df

    # ... existing code ...
    def generate_weather_data(self) -> pd.DataFrame:
        """
        生成天气数据

        特征：
        1. 温度（日周期性、季节性）
        2. 湿度
        3. 风速
        4. 云量（影响光伏发电）
        5. 天气类型（晴、多云、雨、雪等）
        """
        print(f"生成天气数据，共{self.days}天，{self.total_points}个数据点...")

        # 温度数据
        temp_data = np.zeros(self.total_points)
        base_temp = 15.0  # 年平均温度

        # 日温度模式
        daily_temp_pattern = np.zeros(self.points_per_day)
        for i in range(self.points_per_day):
            hour = i * self.interval_minutes / 60.0
            # 温度日变化：凌晨最低，下午最高
            daily_temp_pattern[i] = base_temp + 10 * np.sin(
                np.pi * (hour - 6) / 12 - np.pi / 2
            )

        # 季节温度变化
        seasonal_temp = np.zeros(self.days)
        for day in range(self.days):
            date = self.start_date + timedelta(days=day)
            month = date.month
            # 季节性温度变化（模拟中国北方气候）
            seasonal_temp[day] = base_temp + 10 * np.sin(
                2 * np.pi * (month - 1) / 12 + 0.5
            )

        # 生成完整温度序列
        for day in range(self.days):
            day_start = day * self.points_per_day
            day_end = (day + 1) * self.points_per_day

            # 基础温度 + 日变化 + 季节变化 + 随机波动
            day_temp = (
                daily_temp_pattern
                + seasonal_temp[day]
                + np.random.normal(0, 2, self.points_per_day)
            )
            temp_data[day_start:day_end] = day_temp

        # 湿度数据（与温度负相关）
        humidity_data = np.zeros(self.total_points)
        for day in range(self.days):
            day_start = day * self.points_per_day
            day_end = (day + 1) * self.points_per_day

            # 基础湿度
            base_humidity = 60.0
            # 温度越高，湿度越低
            temp_effect = -0.5 * (temp_data[day_start:day_end] - base_temp)
            # 随机波动
            random_effect = np.random.normal(0, 5, self.points_per_day)
            humidity_data[day_start:day_end] = (
                base_humidity + temp_effect + random_effect
            )

            # 确保湿度在合理范围内
            humidity_data[day_start:day_end] = np.clip(
                humidity_data[day_start:day_end], 20, 100
            )

        # 风速数据
        wind_speed_data = np.zeros(self.total_points)
        for day in range(self.days):
            day_start = day * self.points_per_day
            day_end = (day + 1) * self.points_per_day

            # 基础风速
            base_wind = 3.0
            # 随机波动
            random_wind = np.abs(np.random.normal(0, 1.5, self.points_per_day))
            wind_speed_data[day_start:day_end] = base_wind + random_wind

        # 云量数据（影响光伏发电）- 与光伏数据生成保持一致
        cloud_cover_data = np.zeros(self.total_points)
        weather_type_data = []  # 天气类型编码

        for day in range(self.days):
            day_start = day * self.points_per_day
            day_end = (day + 1) * self.points_per_day

            # 根据光伏数据生成的逻辑，确定每日天气模式
            # 随机生成天气影响
            daily_weather_factor = 1.0
            if np.random.random() < 0.1:  # 10%概率阴天
                daily_weather_factor = 0.3 + 0.4 * np.random.random()
                weather_type = 2  # 阴天
            elif np.random.random() < 0.2:  # 20%概率多云（在之前的10%之外）
                daily_weather_factor = 0.6 + 0.3 * np.random.random()
                weather_type = 1  # 多云
            else:  # 70%概率晴朗
                daily_weather_factor = 0.9 + 0.1 * np.random.random()
                weather_type = 0  # 晴天

            # 根据天气类型设置云量基础值
            if weather_type == 0:  # 晴天
                base_cloud = 0.1
            elif weather_type == 1:  # 多云
                base_cloud = 0.5
            else:  # 阴天
                base_cloud = 0.8

            # 添加日内云量变化（模拟云层移动）
            daily_cloud = np.ones(self.points_per_day) * base_cloud
            for i in range(0, self.points_per_day, 4):  # 每小时可能的变化
                if np.random.random() < 0.3:  # 30%概率有云遮挡
                    duration = np.random.randint(1, 5)  # 持续15-60分钟
                    intensity = 0.3 + 0.5 * np.random.random()
                    for j in range(min(duration, self.points_per_day - i)):
                        if i + j < self.points_per_day:
                            daily_cloud[i + j] = min(
                                1.0,
                                max(
                                    0.0,
                                    daily_cloud[i + j]
                                    + (intensity - daily_cloud[i + j]) * 0.5,
                                ),
                            )

            cloud_cover_data[day_start:day_end] = np.clip(daily_cloud, 0, 1)

            # 判断是否为雨天（5%概率）
            is_rain_day = np.random.random() < 0.05
            if is_rain_day:
                # 雨天，云量更高，天气类型设为雨天
                cloud_cover_data[day_start:day_end] = np.clip(
                    cloud_cover_data[day_start:day_end] + 0.3, 0, 1
                )
                weather_type = 3  # 雨天

            # 将天气类型应用到当天的所有时间点
            for i in range(day_start, day_end):
                weather_type_data.append(weather_type)

        # 为雨天添加额外的湿度
        for day in range(self.days):
            day_start = day * self.points_per_day
            day_end = (day + 1) * self.points_per_day
            # 如果是雨天，增加湿度
            if weather_type_data[day_start] == 3:  # 雨天
                humidity_data[day_start:day_end] = np.clip(
                    humidity_data[day_start:day_end] + 20, 0, 100
                )

        # 创建DataFrame
        df = pd.DataFrame(
            {
                "timestamp": self.timestamps,
                "temperature_celsius": temp_data,
                "humidity_percent": humidity_data,
                "wind_speed_mps": wind_speed_data,
                "cloud_cover": cloud_cover_data,
                "weather_type": weather_type_data,
                "is_rainy": [
                    1 if wt == 3 else 0 for wt in weather_type_data
                ],  # 雨天标识
                "is_cloudy": [
                    1 if wt in [1, 2] else 0 for wt in weather_type_data
                ],  # 云天标识
                "hour": self.timestamps.hour,
                "minute": self.timestamps.minute,
                "day_of_year": self.timestamps.dayofyear,
            }
        )

        # 添加天气相关的滞后特征
        df["temp_lag_96"] = df["temperature_celsius"].shift(96)  # 24小时前温度
        df["temp_lag_672"] = df["temperature_celsius"].shift(672)  # 1周前温度

        # 添加滚动统计特征
        df["temp_rolling_mean_24h"] = (
            df["temperature_celsius"].rolling(window=96, min_periods=1).mean()
        )
        df["temp_rolling_std_24h"] = (
            df["temperature_celsius"].rolling(window=96, min_periods=1).std()
        )
        df["humidity_rolling_mean_24h"] = (
            df["humidity_percent"].rolling(window=96, min_periods=1).mean()
        )

        # 填充NaN值
        df = df.bfill().ffill()

        print(
            f"天气数据生成完成，温度范围: {df['temperature_celsius'].min():.2f} - {df['temperature_celsius'].max():.2f}°C, "
            f"湿度范围: {df['humidity_percent'].min():.2f} - {df['humidity_percent'].max():.2f}%, "
            f"云量范围: {df['cloud_cover'].min():.2f} - {df['cloud_cover'].max():.2f}"
        )

        return df

    def _is_holiday(self, day: int) -> bool:
        """判断是否为节假日"""
        date = self.start_date + timedelta(days=day)

        # # 简单模拟节假日（每月1号，春节，国庆等）
        # if date.day == 1:  # 每月1号
        #     return True
        # elif date.month == 1 and 1 <= date.day <= 7:  # 春节
        #     return True
        # elif date.month == 10 and 1 <= date.day <= 7:  # 国庆
        #     return True
        # elif date.month == 5 and 1 <= date.day <= 3:  # 五一
        #     return True
        # return False
        # 使用 chinese_calendar 库判断是否为节假日
        is_holiday, holiday_name = chinese_calendar.get_holiday_detail(date)
        return is_holiday

    def _get_price_period(self, timestamps: pd.DatetimeIndex) -> pd.Series:
        """获取电价时段标签"""
        periods = []
        for ts in timestamps:
            hour = ts.hour
            if hour < 7:
                periods.append("valley")
            elif hour < 10:
                periods.append("flat")
            elif hour < 15:
                periods.append("peak")
            elif hour < 18:
                periods.append("flat")
            elif hour < 22:
                periods.append("peak")
            else:
                periods.append("valley")
        return pd.Series(periods, index=timestamps)

    def _is_peak_hour(self, timestamps: pd.DatetimeIndex) -> pd.Series:
        """判断是否为峰时"""
        peak_hours = ((timestamps.hour >= 10) & (timestamps.hour < 15)) | (
            (timestamps.hour >= 18) & (timestamps.hour < 22)
        )
        return peak_hours

    def generate_all_data(
        self, save_dir: str = "./data/sample"
    ) -> Dict[str, pd.DataFrame]:
        """生成所有数据并保存"""
        print(f"\n{'='*60}")
        print("开始生成15分钟间隔历史样本数据")
        print(
            f"时间范围: {self.start_date.date()} 到 {(self.start_date + timedelta(days=self.days-1)).date()}"
        )
        print(f"总天数: {self.days} 天")
        print(f"数据点数: {self.total_points} 个")
        print(f"时间间隔: {self.interval_minutes} 分钟")
        print(f"{'='*60}\n")

        # 生成各类型数据
        load_df = self.generate_load_data()
        pv_df = self.generate_pv_data()
        price_df = self.generate_price_data()
        weather_df = self.generate_weather_data()  # 新增天气数据

        # 合并数据集
        merged_df = pd.DataFrame({"timestamp": self.timestamps})
        merged_df = merged_df.merge(
            load_df[["timestamp", "load_mw", "is_weekend", "is_holiday"]],
            on="timestamp",
        )
        merged_df = merged_df.merge(
            pv_df[["timestamp", "pv_mw", "is_daytime"]], on="timestamp"
        )
        merged_df = merged_df.merge(
            price_df[["timestamp", "price_yuan_per_mwh", "is_peak", "price_period"]],
            on="timestamp",
        )
        # 合并天气数据
        merged_df = merged_df.merge(
            weather_df[
                [
                    "timestamp",
                    "temperature_celsius",
                    "humidity_percent",
                    "wind_speed_mps",
                    "cloud_cover",
                    "weather_type",
                ]
            ],
            on="timestamp",
        )

        # 添加衍生特征
        merged_df["net_load"] = merged_df["load_mw"] - merged_df["pv_mw"]
        merged_df["net_load"] = np.maximum(merged_df["net_load"], 0)

        # 基于天气的衍生特征
        merged_df["temp_load_factor"] = np.where(
            merged_df["temperature_celsius"] > 25,
            (merged_df["temperature_celsius"] - 25) * 0.02,  # 高温时空调负荷增加
            np.where(
                merged_df["temperature_celsius"] < 5,
                (5 - merged_df["temperature_celsius"]) * 0.015,  # 低温时取暖负荷增加
                0,
            ),
        )
        merged_df["weather_pv_factor"] = (
            1 - merged_df["cloud_cover"]
        ) * 0.9  # 云量影响光伏出力

        # 保存数据
        save_path = Path(save_dir)
        save_path.mkdir(parents=True, exist_ok=True)

        # 保存单个文件
        load_file = save_path / f"historical_load_15min_{self.days}d.csv"
        pv_file = save_path / f"historical_pv_15min_{self.days}d.csv"
        price_file = save_path / f"historical_price_15min_{self.days}d.csv"
        weather_file = (
            save_path / f"historical_weather_15min_{self.days}d.csv"
        )  # 新增天气数据文件
        merged_file = save_path / f"merged_dataset_15min_{self.days}d.csv"

        load_df.to_csv(load_file, index=False)
        pv_df.to_csv(pv_file, index=False)
        price_df.to_csv(price_file, index=False)
        weather_df.to_csv(weather_file, index=False)  # 保存天气数据
        merged_df.to_csv(merged_file, index=False)

        # 保存元数据
        metadata = {
            "generated_at": datetime.now().isoformat(),
            "start_date": self.start_date.isoformat(),
            "days": self.days,
            "interval_minutes": self.interval_minutes,
            "total_points": self.total_points,
            "data_files": {
                "load": str(load_file),
                "pv": str(pv_file),
                "price": str(price_file),
                "weather": str(weather_file),  # 新增天气数据文件
                "merged": str(merged_file),
            },
            "data_statistics": {
                "load": {
                    "min": float(load_df["load_mw"].min()),
                    "max": float(load_df["load_mw"].max()),
                    "mean": float(load_df["load_mw"].mean()),
                    "std": float(load_df["load_mw"].std()),
                },
                "pv": {
                    "min": float(pv_df["pv_mw"].min()),
                    "max": float(pv_df["pv_mw"].max()),
                    "mean": float(pv_df["pv_mw"].mean()),
                    "std": float(pv_df["pv_mw"].std()),
                },
                "price": {
                    "min": float(price_df["price_yuan_per_mwh"].min()),
                    "max": float(price_df["price_yuan_per_mwh"].max()),
                    "mean": float(price_df["price_yuan_per_mwh"].mean()),
                    "std": float(price_df["price_yuan_per_mwh"].std()),
                },
                "weather": {  # 新增天气数据统计
                    "temperature": {
                        "min": float(weather_df["temperature_celsius"].min()),
                        "max": float(weather_df["temperature_celsius"].max()),
                        "mean": float(weather_df["temperature_celsius"].mean()),
                        "std": float(weather_df["temperature_celsius"].std()),
                    },
                    "humidity": {
                        "min": float(weather_df["humidity_percent"].min()),
                        "max": float(weather_df["humidity_percent"].max()),
                        "mean": float(weather_df["humidity_percent"].mean()),
                        "std": float(weather_df["humidity_percent"].std()),
                    },
                    "wind_speed": {
                        "min": float(weather_df["wind_speed_mps"].min()),
                        "max": float(weather_df["wind_speed_mps"].max()),
                        "mean": float(weather_df["wind_speed_mps"].mean()),
                        "std": float(weather_df["wind_speed_mps"].std()),
                    },
                },
            },
        }

        metadata_file = save_path / f"metadata_{self.days}d.json"
        with open(metadata_file, "w", encoding="utf-8") as f:
            json.dump(metadata, f, ensure_ascii=False, indent=2)

        print(f"\n{'='*60}")
        print("数据生成完成！")
        print(f"生成的文件：")
        print(f"  1. 负荷数据: {load_file}")
        print(f"  2. 光伏数据: {pv_file}")
        print(f"  3. 电价数据: {price_file}")
        print(f"  4. 天气数据: {weather_file}")  # 新增天气数据文件
        print(f"  5. 合并数据: {merged_file}")
        print(f"  6. 元数据: {metadata_file}")
        print(f"{'='*60}")

        # 可视化
        self.visualize_data(
            load_df, pv_df, price_df, weather_df, save_dir
        )  # 修改可视化函数调用

        return {
            "load": load_df,
            "pv": pv_df,
            "price": price_df,
            "weather": weather_df,
            "merged": merged_df,
        }

    # ... existing code ...
    def visualize_data(
        self,
        load_df: pd.DataFrame,
        pv_df: pd.DataFrame,
        price_df: pd.DataFrame,
        weather_df: pd.DataFrame,  # 新增天气数据参数
        save_dir: Path,
    ):
        """可视化生成的数据"""
        try:
            print("\n生成数据可视化图表...")

            plt.rcParams["font.sans-serif"] = [
                "SimHei",
                "DejaVu Sans",
            ]  # 用来正常显示中文标签
            plt.rcParams["axes.unicode_minus"] = False  # 用来正常显示负号

            # 创建子图 - 现在是4行2列，包括天气数据
            fig, axes = plt.subplots(4, 2, figsize=(16, 16))

            # 1. 负荷数据
            ax1 = axes[0, 0]
            sample_days = min(7, self.days)
            sample_points = sample_days * self.points_per_day

            ax1.plot(
                load_df["timestamp"].iloc[:sample_points],
                load_df["load_mw"].iloc[:sample_points],
                color="blue",
                linewidth=1,
                alpha=0.7,
            )
            ax1.set_title(f"负荷数据 (前{sample_days}天)", fontsize=12)
            ax1.set_ylabel("负荷 (MW)")
            ax1.grid(True, alpha=0.3)
            ax1.tick_params(axis="x", rotation=45)

            ax1_hist = axes[0, 1]
            ax1_hist.hist(
                load_df["load_mw"],
                bins=50,
                color="blue",
                alpha=0.7,
                edgecolor="black",
            )
            ax1_hist.set_title("负荷分布", fontsize=12)
            ax1_hist.set_xlabel("负荷 (MW)")
            ax1_hist.set_ylabel("频次")
            ax1_hist.grid(True, alpha=0.3)

            # 2. 光伏数据
            ax2 = axes[1, 0]
            ax2.plot(
                pv_df["timestamp"].iloc[:sample_points],
                pv_df["pv_mw"].iloc[:sample_points],
                color="orange",
                linewidth=1,
                alpha=0.7,
            )
            ax2.set_title(f"光伏数据 (前{sample_days}天)", fontsize=12)
            ax2.set_ylabel("光伏出力 (MW)")
            ax2.grid(True, alpha=0.3)
            ax2.tick_params(axis="x", rotation=45)

            ax2_hist = axes[1, 1]
            ax2_hist.hist(
                pv_df["pv_mw"],
                bins=50,
                color="orange",
                alpha=0.7,
                edgecolor="black",
            )
            ax2_hist.set_title("光伏出力分布", fontsize=12)
            ax2_hist.set_xlabel("光伏出力 (MW)")
            ax2_hist.set_ylabel("频次")
            ax2_hist.grid(True, alpha=0.3)

            # 3. 电价数据
            ax3 = axes[2, 0]
            ax3.plot(
                price_df["timestamp"].iloc[:sample_points],
                price_df["price_yuan_per_mwh"].iloc[:sample_points],
                color="green",
                linewidth=1,
                alpha=0.7,
            )
            ax3.set_title(f"电价数据 (前{sample_days}天)", fontsize=12)
            ax3.set_ylabel("电价 (元/MWh)")
            ax3.grid(True, alpha=0.3)
            ax3.tick_params(axis="x", rotation=45)

            ax3_hist = axes[2, 1]
            ax3_hist.hist(
                price_df["price_yuan_per_mwh"],
                bins=50,
                color="green",
                alpha=0.7,
                edgecolor="black",
            )
            ax3_hist.set_title("电价分布", fontsize=12)
            ax3_hist.set_xlabel("电价 (元/MWh)")
            ax3_hist.set_ylabel("频次")
            ax3_hist.grid(True, alpha=0.3)

            # 4. 天气数据
            ax4 = axes[3, 0]
            ax4_twin = ax4.twinx()  # 创建双y轴
            ax4.plot(
                weather_df["timestamp"].iloc[:sample_points],
                weather_df["temperature_celsius"].iloc[:sample_points],
                color="red",
                linewidth=1,
                alpha=0.7,
                label="温度",
            )
            ax4_twin.plot(
                weather_df["timestamp"].iloc[:sample_points],
                weather_df["humidity_percent"].iloc[:sample_points],
                color="blue",
                linewidth=1,
                alpha=0.7,
                label="湿度",
            )
            ax4.set_title(f"天气数据 (前{sample_days}天)", fontsize=12)
            ax4.set_ylabel("温度 (°C)", color="red")
            ax4_twin.set_ylabel("湿度 (%)", color="blue")
            ax4.grid(True, alpha=0.3)
            ax4.tick_params(axis="x", rotation=45)

            # 添加图例
            lines1, labels1 = ax4.get_legend_handles_labels()
            lines2, labels2 = ax4_twin.get_legend_handles_labels()
            ax4.legend(lines1 + lines2, labels1 + labels2, loc="upper left")

            ax4_hist = axes[3, 1]
            ax4_hist.hist(
                weather_df["cloud_cover"],
                bins=50,
                color="gray",
                alpha=0.7,
                edgecolor="black",
            )
            ax4_hist.set_title("云量分布", fontsize=12)
            ax4_hist.set_xlabel("云量")
            ax4_hist.set_ylabel("频次")
            ax4_hist.grid(True, alpha=0.3)

            plt.tight_layout()

            # 保存图表
            plot_file = save_dir + "/" + f"data_visualization_{self.days}d.png"
            plt.savefig(plot_file, dpi=300, bbox_inches="tight")
            plt.close()

            print(f"可视化图表已保存: {plot_file}")

        except Exception as e:
            print(f"可视化失败: {e}")


def parse_arguments():
    """解析命令行参数"""
    parser = argparse.ArgumentParser(
        description="15分钟间隔历史样本数据生成器",
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )

    parser.add_argument(
        "--start-date",
        type=str,
        default="2023-01-01",
        help="开始日期 (YYYY-MM-DD), 默认: 2023-01-01",
    )

    parser.add_argument("--days", type=int, default=30, help="生成天数, 默认: 30天")

    parser.add_argument(
        "--interval",
        type=int,
        default=15,
        choices=[5, 10, 15, 30, 60],
        help="时间间隔 (分钟), 默认: 15分钟",
    )

    parser.add_argument(
        "--output-dir",
        type=str,
        default="./data/sample",
        help="输出目录, 默认: ./data/sample",
    )

    parser.add_argument("--visualize", action="store_true", help="生成可视化图表")

    parser.add_argument("--seed", type=int, default=42, help="随机种子, 默认: 42")

    return parser.parse_args()


def main():
    """主函数"""
    args = parse_arguments()

    # 设置随机种子
    np.random.seed(args.seed)

    print("=" * 60)
    print("15分钟间隔历史样本数据生成器")
    print("=" * 60)

    try:
        # 创建数据生成器
        generator = TimeSeriesDataGenerator(
            start_date=args.start_date, days=args.days, interval_minutes=args.interval
        )

        # 生成数据
        data = generator.generate_all_data(save_dir=args.output_dir)

        # 显示数据统计信息
        print("\n数据统计摘要:")
        print("-" * 40)

        for data_type, df in data.items():
            if data_type == "merged" or data_type == "weather":
                continue

            if data_type == "load":
                col = "load_mw"
                unit = "MW"
            elif data_type == "pv":
                col = "pv_mw"
                unit = "MW"
            elif data_type == "price":  # price
                col = "price_yuan_per_mwh"
                unit = "元/MWh"

            print(f"{data_type.upper()}数据:")
            print(f"  最小值: {df[col].min():.2f} {unit}")
            print(f"  最大值: {df[col].max():.2f} {unit}")
            print(f"  平均值: {df[col].mean():.2f} {unit}")
            print(f"  标准差: {df[col].std():.2f} {unit}")
            print()

        print("=" * 60)
        print("数据生成完成！")

    except Exception as e:
        print(f"数据生成失败: {e}")
        import traceback

        traceback.print_exc()


if __name__ == "__main__":
    main()
