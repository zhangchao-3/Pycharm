import pandas as pd
import matplotlib.pyplot as plt
import sys

# -------------------------- 完全固定配置，不用改任何东西 --------------------------
# 你的CSV文件完整路径（直接用你给的路径，不用改）
file_path = r"C:\Users\admin\Documents\WXWork\1688854908759581\Cache\File\2026-06\2号测试仪器.csv"
# Excel列号固定：D列=4、E列=5、F列=6、AN列=40，完全对应你说的列
x_col_excel = 40  # AN列，时间横轴
y_cols_excel = [4, 5, 6]  # D/E/F列，三个纵轴
# 时间范围固定：2026-06-03 02:00-02:30，不用改
start_time = "2026-06-03 02:00:00"
end_time = "2026-06-03 02:30:00"
# -------------------------------------------------------------------------------------

# 1. 自动处理CSV编码，彻底解决中文乱码报错
print("="*80)
print("正在读取CSV文件，自动适配编码...")
encodings = ["gbk", "utf-8", "utf-8-sig", "gb2312"]
df = None
for enc in encodings:
    try:
        df = pd.read_csv(file_path, encoding=enc)
        print(f"✅ 编码适配成功，使用编码：{enc}")
        break
    except Exception as e:
        continue
if df is None:
    print("❌ 读取CSV失败，请检查文件路径是否正确，文件是否被占用")
    sys.exit(1)

# 2. 自动打印所有列，核对Excel列号和列名
print("="*80)
print("CSV列清单（Excel列号 → 真实列名）：")
for excel_col_num, col_name in enumerate(df.columns, 1):
    print(f"Excel列号：{excel_col_num:2d} → 列名：{col_name}")
print("="*80)

# 3. 核对列号是否存在，提前报错
max_col = len(df.columns)
if x_col_excel > max_col:
    print(f"❌ 你指定的AN列（Excel列号{x_col_excel}）不存在，CSV只有{max_col}列")
    sys.exit(1)
for col in y_cols_excel:
    if col > max_col:
        print(f"❌ 你指定的列（Excel列号{col}）不存在，CSV只有{max_col}列")
        sys.exit(1)

# 4. 转换Excel列号为pandas索引
x_col_iloc = x_col_excel - 1
y_cols_iloc = [col - 1 for col in y_cols_excel]

# 5. 打印核对的目标列信息
print("✅ 目标列核对成功：")
print(f"  横轴（AN列）：Excel列号{x_col_excel} → 列名：{df.columns[x_col_iloc]}")
for i, excel_col in enumerate(y_cols_excel, 1):
    print(f"  纵轴{i}列：Excel列号{excel_col} → 列名：{df.columns[y_cols_iloc[i-1]]}")
print("="*80)

# 6. 转换时间列格式，自动处理异常
print("正在转换时间格式...")
df.iloc[:, x_col_iloc] = pd.to_datetime(df.iloc[:, x_col_iloc], errors="coerce")
# 筛选时间范围
mask = (df.iloc[:, x_col_iloc] >= start_time) & (df.iloc[:, x_col_iloc] <= end_time)
df_filtered = df.loc[mask].copy()

# 7. 核对筛选后的数据
print(f"筛选前总数据：{len(df)} 条")
print(f"筛选后 {start_time} ~ {end_time} 数据：{len(df_filtered)} 条")
if len(df_filtered) == 0:
    print("⚠️  警告：该时间段内没有数据，请检查：")
    print("    1. CSV里的时间是否是2026-06-03的")
    print("    2. 时间列的格式是否正确")
    print("    3. 2:00-2:30之间是否有测量数据")
    print("="*80)
    sys.exit(1)
print("="*80)

# 8. 绘制3联趋势图，自动解决中文乱码
print("正在绘制趋势图...")
plt.rcParams["font.family"] = ["SimHei", "Microsoft YaHei", "WenQuanYi Micro Hei"]
plt.rcParams["axes.unicode_minus"] = False

# 创建3行1列子图，共用X轴
fig, axes = plt.subplots(nrows=3, ncols=1, figsize=(14, 10), sharex=True)
# 专业配色
colors = ["#2E86AB", "#A23B72", "#F18F01"]
# 子图标题
titles = [f"{df.columns[iloc]} 变化趋势" for iloc in y_cols_iloc]

# 循环绘制3个趋势图
for i in range(3):
    ax = axes[i]
    y_iloc = y_cols_iloc[i]
    ax.plot(df_filtered.iloc[:, x_col_iloc], df_filtered.iloc[:, y_iloc],
            color=colors[i], linewidth=2, marker='o', markersize=4, alpha=0.8)
    ax.set_title(titles[i], fontsize=14, pad=10)
    ax.set_ylabel(df.columns[y_iloc], fontsize=12)
    ax.grid(True, alpha=0.3)

# 整体设置
fig.suptitle("2号测试仪器 - 2026-06-03 02:00~02:30 数据趋势分析", fontsize=16, y=0.95)
axes[-1].set_xlabel(df.columns[x_col_iloc], fontsize=12)
fig.autofmt_xdate()  # 自动调整时间轴，避免文字重叠
plt.tight_layout()

# 保存高清图片
save_path = "2号测试仪器_2点到2点半趋势图.png"
plt.savefig(save_path, dpi=300, bbox_inches='tight')
print(f"✅ 趋势图已保存到：{save_path}")
print("="*80)

# 弹窗显示图表
plt.show()