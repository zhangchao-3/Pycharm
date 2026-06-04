import pandas as pd

# 你的CSV文件路径，直接用你给的，不用改
file_path = r"C:\Users\admin\Documents\WXWork\1688854908759581\Cache\File\2026-06\2号测试仪器.csv"

# 自动适配中文编码，不会报乱码错误
encodings = ["gbk", "utf-8", "utf-8-sig", "gb2312"]
df = None
for enc in encodings:
    try:
        df = pd.read_csv(file_path, encoding=enc)
        break
    except:
        continue

# 打印所有列的Excel列号+真实列名
print("="*100)
print("CSV所有列清单（Excel列号 → 真实列名）：")
for excel_col_num, col_name in enumerate(df.columns, 1):
    print(f"Excel列号：{excel_col_num:2d} | 列名：{col_name}")
print("="*100)

# 打印前10行数据预览，确认D/E/F/AN列的内容
print("前10行数据预览：")
print(df.head(10))
print("="*100)