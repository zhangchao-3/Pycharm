import numpy as np

# ===================== 1. 常数 =====================
c = 299792458.0  # 光速
lam = 0.1903  # L1波长(m)

# ===================== 2. 已知：基站坐标（CORS基准站） =====================
base_x, base_y, base_z = 1000000.0, 2000000.0, 3000000.0  # 已知精确坐标

# ===================== 3. 卫星位置 =====================
sat = np.array([
    [15600000, 7500000, 20000000],
    [18700000, 2500000, 18000000],
    [17600000, -8000000, 15000000],
])

# ===================== 4. 模拟观测值（基站 + 移动站） =====================
# 伪距 P / 载波相位 L
P_base = np.array([22210000.1, 21350000.5, 20980000.7])
P_rover = np.array([22210005.2, 21350010.3, 20980008.1])

L_base = np.array([22210000.0, 21350000.3, 20980000.5])
L_rover = np.array([22210004.8, 21350009.7, 20980007.9])


# ===================== 5. 修复后的双差函数（参数匹配） =====================
def dd_diff(x, y, z, N1, N2):
    residuals = []
    # 参考星0
    r0_b = np.linalg.norm(sat[0] - [base_x, base_y, base_z])
    r0_r = np.linalg.norm(sat[0] - [x, y, z])

    # 卫星1
    r1_b = np.linalg.norm(sat[1] - [base_x, base_y, base_z])
    r1_r = np.linalg.norm(sat[1] - [x, y, z])
    dd_rho1 = (r1_r - r0_r) - (r1_b - r0_b)
    dd_P1 = (P_rover[1] - P_rover[0]) - (P_base[1] - P_base[0])
    residuals.append(dd_P1 - dd_rho1)
    dd_L1 = (L_rover[1] - L_rover[0]) - (L_base[1] - L_base[0])
    residuals.append(dd_L1 - (dd_rho1 + lam * N1))

    # 卫星2
    r2_b = np.linalg.norm(sat[2] - [base_x, base_y, base_z])
    r2_r = np.linalg.norm(sat[2] - [x, y, z])
    dd_rho2 = (r2_r - r0_r) - (r2_b - r0_b)
    dd_P2 = (P_rover[2] - P_rover[0]) - (P_base[2] - P_base[0])
    residuals.append(dd_P2 - dd_rho2)
    dd_L2 = (L_rover[2] - L_rover[0]) - (L_base[2] - L_base[0])
    residuals.append(dd_L2 - (dd_rho2 + lam * N2))

    return residuals


# ===================== 6. 最小二乘求解 =====================
# 待估参数：位置 + 2个模糊度（共5个）
x = np.array([1000003.0, 2000004.0, 3000005.0, 0.0, 0.0])

for _ in range(10):
    b = dd_diff(*x)
    # 数值求雅可比
    H = []
    dx_step = 1e-6
    for i in range(len(x)):
        x[i] += dx_step
        b1 = dd_diff(*x)
        x[i] -= dx_step
        db = np.array(b1) - np.array(b)
        H.append(db / dx_step)
    H = np.array(H).T
    dx = np.linalg.lstsq(H, -np.array(b), rcond=None)[0]
    x += dx
    if np.linalg.norm(dx) < 1e-6:
        break

# ===================== 7. 模糊度固定（RTK 灵魂） =====================
x[3:] = np.round(x[3:])  # 固定为整数

# 最终解
x_rover, y_rover, z_rover, N1, N2 = x

# ===================== 8. 输出结果 =====================
print("==== 网络RTK（CORS）定位结果 ====")
print(f"移动站 X = {x_rover:.3f} m")
print(f"移动站 Y = {y_rover:.3f} m")
print(f"移动站 Z = {z_rover:.3f} m")
print(f"双差模糊度 N1 = {N1:.0f}")
print(f"双差模糊度 N2 = {N2:.0f}")