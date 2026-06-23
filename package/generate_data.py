import pandas as pd
import random

# 1. 设置实验参数
# 物品数量python generate_data.py
num_items = 1000
# 文件名设定
file_name = "学号-姓名-数据.xlsx"

# 2. 生成随机数据
# 重量：1~100之间的随机数
# 价值：100~1000之间的随机数，保留两位小数
data = {
    "物品编号": range(1, num_items + 1),
    "物品重量": [round(random.uniform(1, 100), 2) for _ in range(num_items)],
    "物品价值": [round(random.uniform(100, 1000), 2) for _ in range(num_items)]
}

# 3. 创建 DataFrame 并导出
df = pd.DataFrame(data)
df.to_excel(file_name, index=False)

print(f"数据已成功生成并保存为: {file_name}")