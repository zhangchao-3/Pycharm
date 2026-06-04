# This is a sample Python script.
# -*- coding: utf-8 -*-
"""
芯片信息查询与寿命评估工具
功能：
1. 查询芯片官方标称寿命
2. 评估环境因素（温度、电压）对寿命的影响
3. 输出专业的评估报告
"""

import math


def get_chip_life(model_name, temp=25, voltage=1.0):
    """
    评估芯片寿命
    :param model_name: 芯片型号
    :param temp: 工作温度（摄氏度）
    :param voltage: 电压倍率（1.0为额定电压）
    :return: 评估报告字典
    """

    # 模拟数据库：不同等级芯片的基础寿命（小时）
    # 10年 = 87600小时，20年 = 175200小时
    chip_db = {
        "STM32F103": {"grade": "工业级", "base_life": 175200, "temp_rating": 85},
        "ATmega328P": {"grade": "消费级", "base_life": 87600, "temp_rating": 70},
        "CY7C68013A": {"grade": "商用级", "base_life": 120000, "temp_rating": 85},
        # 通用型号，用于查询未知芯片
        "DEFAULT": {"grade": "未知等级", "base_life": 100000, "temp_rating": 70}
    }

    # 获取芯片数据，不存在则使用默认
    data = chip_db.get(model_name, chip_db["DEFAULT"])

    # 1. 温度加速因子计算（阿伦尼乌斯定律简化版）
    # 温度每升高10℃，寿命约减半
    temp_factor = 1.0
    if temp > data["temp_rating"]:
        delta = temp - data["temp_rating"]
        temp_factor = math.pow(0.5, delta / 10)
        life_status = f"高温预警（超出额定温度{data['temp_rating']}℃）"
    elif temp < 25:
        life_status = "低温环境（寿命通常优于常温）"
    else:
        life_status = "标准工作环境"

    # 2. 电压加速因子（过压会急剧缩短寿命）
    voltage_factor = 1.0
    if voltage > 1.05:
        voltage_factor = math.pow(voltage, 20)  # 电压对寿命影响极大
        life_status += " | 严重过压，寿命急剧缩短"
    elif voltage > 1.0:
        life_status += " | 微过压"

    # 3. 最终计算寿命
    actual_life_hours = data["base_life"] * temp_factor * voltage_factor
    actual_life_years = actual_life_hours / 8760  # 换算成年

    # 4. 生成建议
    if actual_life_years > 15:
        suggestion = "🔋 极佳：芯片状态良好，适合长期工业部署"
    elif actual_life_years > 8:
        suggestion = "✅ 优秀：满足常规10年使用需求"
    elif actual_life_years > 3:
        suggestion = "⚠️ 中等：适合短期项目，需注意散热与电源"
    else:
        suggestion = "❌ 堪忧：建议尽快更换或降低负载运行"

    return {
        "型号": model_name,
        "等级": data["grade"],
        "额定寿命(年)": round(data["base_life"] / 8760, 1),
        "当前环境温度": f"{temp}℃",
        "电压倍率": voltage,
        "环境影响因子": f"T:{temp_factor:.2f}, V:{voltage_factor:.2f}",
        "预估剩余寿命(年)": round(actual_life_years, 1),
        "状态": life_status,
        "专业建议": suggestion
    }


def print_report(report):
    """格式化打印评估报告"""
    print("=" * 50)
    print(f"📊 芯片寿命评估专业报告 - {report['型号']}")
    print("=" * 50)

    # 定义要打印的键值对
    info_items = [
        ("芯片等级", report["等级"]),
        ("官方标称寿命", f"{report['额定寿命(年)']} 年"),
        ("当前工况温度", report["当前环境温度"]),
        ("电压稳定性", report["电压倍率"]),
        ("环境衰减系数", report["环境影响因子"]),
        ("🔴 预估最终寿命", f"\033[1;31m{report['预估剩余寿命(年)']} 年\033[0m"),  # 红色高亮
        ("运行状态", report["状态"]),
        ("维护建议", report["专业建议"])
    ]

    # 循环打印
    for key, value in info_items:
        print(f"▶ {key:<12}: {value}")

    print("=" * 50)


# --- 主程序 ---
if __name__ == "__main__":
    print("👋 欢迎使用芯片寿命评估工具 v1.0")
    print("提示：输入型号可查询精准数据，仅按回车将使用默认测试数据\n")

    # 1. 获取用户输入
    try:
        chip_model = input("请输入芯片型号（如 STM32F103）：").strip() or "STM32F103"
        temp_input = int(input("请输入预计工作温度（℃，默认25）：") or 25)
        voltage_input = float(input("请输入电压倍率（1.0为额定，默认1.0）：") or 1.0)
    except ValueError:
        print("❌ 输入格式错误，将使用默认参数运行")
        chip_model = "STM32F103"
        temp_input = 25
        voltage_input = 1.0

    # 2. 执行评估
    result = get_chip_life(chip_model, temp_input, voltage_input)

    # 3. 输出报告（支持终端颜色）
    print_report(result)

    # 4. 额外提示
    if temp_input > 60:
        print("\n💡 关键提醒：高温环境强烈建议加装散热片或风扇！")
    if voltage_input > 1.1:
        print("\n💡 关键提醒：过压运行会极大加速芯片老化，请立即检查电源！")