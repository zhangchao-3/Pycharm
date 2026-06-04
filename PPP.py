import numpy as np
from scipy.optimize import least_squares

# 1. 基本常数
c = 299792458.0  # 光速 m/s

# 2. 4颗卫星的坐标 (X, Y, Z) 单位：米
# 这是模拟真实卫星位置，你可以替换成真实星历
satellites = np.array([
    [15600000, 7500000, 20000000],
    [18700000, 2500000, 18000000],
    [17600000, -8000000, 15000000],
    [19800000, 5500000, 13000000]
])

# 3. 4颗卫星对应的伪距观测值 P_i (米)
# 这些是模拟观测值，实际中由接收机测量得到
pseudoranges = np.array([22210000.1, 21350000.5, 20980000.7, 18990000.3])


# 4. 定义要求解的方程（核心！对应你要的公式）
# 待求变量：x = [x, y, z, dt]
def equations(x):
    residuals = []
    for i in range(4):
        Xi, Yi, Zi = satellites[i]
        Pi = pseudoranges[i]

        # 几何距离
        dist = np.sqrt((Xi - x[0]) ** 2 + (Yi - x[1]) ** 2 + (Zi - x[2]) ** 2)

        # 伪距公式：P = 几何距离 + c*钟差
        # 残差 = 左边 - 右边
        res = Pi - (dist + c * x[3])
        residuals.append(res)

    return residuals


# 5. 初始猜测值 (x, y, z, 钟差)
x0 = np.array([0, 0, 0, 0])

# 6. 求解！
result = least_squares(equations, x0)

# 7. 输出结果
x, y, z, dt = result.x
print("=== 定位结果 ===")
print(f"接收机位置 X = {x:.2f} m")
print(f"接收机位置 Y = {y:.2f} m")
print(f"接收机位置 Z = {z:.2f} m")
print(f"接收机钟差 δt = {dt:.10f} 秒")