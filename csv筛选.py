import pandas as pd
import shutil

# 原文件路径
file_path = r"C:\Users\admin\Documents\WXWork\1688854908759581\Cache\File\2026-04\2026-04-22-12-预发卫星修复-2026-04-22-12-result.csv"

# 自动备份原文件
backup_path = file_path.replace(".csv", "_备份.csv")
shutil.copy(file_path, backup_path)
print("✅ 已自动备份原文件")

# 读取 → 筛选 → 覆盖
df = pd.read_csv(file_path, encoding="utf-8")
df = df[df["总分"] > 99]
df.to_csv(file_path, index=False, encoding="utf-8")

print("✅ 筛选完成！原文件已更新")
print(f"📊 最终行数：{len(df)}")