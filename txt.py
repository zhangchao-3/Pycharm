import os

# 你的文件路径
input_path = r"C:\Users\admin\Documents\WXWork\1688854908759581\Cache\File\2026-04\nrtk_cell_result.txt"
output_path = r"C:\Users\admin\Documents\WXWork\1688854908759581\Cache\File\2026-04\nrtk_cell_result_大于75.txt"

def filter_data():
    if not os.path.exists(input_path):
        print("❌ 错误：找不到文件，请检查路径")
        return

    total = 0

    with open(input_path, 'r', encoding='utf-8') as f_in, \
         open(output_path, 'w', encoding='utf-8') as f_out:

        for line in f_in:
            line = line.strip()
            if not line:
                continue

            # 匹配你的格式：'cellScore': 65.789xxx
            if "'cellScore'" in line:
                try:
                    # 提取分数
                    score_part = line.split("'cellScore':")[1]
                    score_str = score_part.split(",")[0].strip()
                    score = float(score_str)

                    # 筛选大于70
                    if score > 75:
                        f_out.write(line + "\n")
                        total += 1
                except:
                    # 出错的行直接跳过
                    continue

    print("✅ 筛选完成！")
    print(f"📊 符合条件（cellScore > 75）的行数：{total}")
    print(f"📁 结果已保存到：\n{output_path}")

if __name__ == '__main__':
    filter_data()