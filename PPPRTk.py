import numpy as np

# ---------------------- 1. 常数与模拟观测 ----------------------
c = 299792458.0  # 光速 (m/s)
lam = 0.1903  # L1波长 (m)

# 4颗卫星坐标 (m)
sat = np.array([
    [15600000, 7500000, 20000000],
    [18700000, 2500000, 18000000],
    [17600000, -8000000, 15000000],
    [19800000, 5500000, 13000000]
])

# 模拟伪距P、载波L（含噪声）
P = np.array([22210000.1, 21350000.5, 20980000.7, 18990000.3])
L = np.array([22210000.1 + 0.5 * lam,
              21350000.5 + 1.2 * lam,
              20980000.7 - 0.8 * lam,
              18990000.3 + 2.1 * lam])

# SSR改正（模拟：吸收卫星轨道/钟差/电离层/对流层）
ssr_orb = np.array([0.12, -0.08, 0.05, -0.10])  # 轨道改正
ssr_clk = np.array([-0.05, 0.03, -0.02, 0.07])  # 钟差改正
ssr_ion = np.array([0.21, 0.18, 0.25, 0.15])  # 电离层
ssr_trop = np.array([0.08, 0.10, 0.07, 0.12])  # 对流层

# 修正后观测值
P_corr = P - ssr_orb - c * ssr_clk - ssr_ion - ssr_trop
L_corr = L - ssr_orb - c * ssr_clk + ssr_ion - ssr_trop

# ---------------------- 2. 非差定位（浮点解） ----------------------
# 待估参数：x,y,z,dt,N1,N2,N3,N4
x = np.array([0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0])
max_iter = 10

for _ in range(max_iter):
    H = []
    b = []
    for i in range(4):
        Xi, Yi, Zi = sat[i]
        # 几何距离
        r = np.sqrt((Xi - x[0]) ** 2 + (Yi - x[1]) ** 2 + (Zi - x[2]) ** 2)

        # 伪距方程
        h_p = [-(Xi - x[0]) / r, -(Yi - x[1]) / r, -(Zi - x[2]) / r, c, 0, 0, 0, 0]
        b_p = P_corr[i] - (r + c * x[3])
        H.append(h_p)
        b.append(b_p)

        # 载波方程
        h_l = [-(Xi - x[0]) / r, -(Yi - x[1]) / r, -(Zi - x[2]) / r, c, lam if i == 0 else 0, lam if i == 1 else 0,
               lam if i == 2 else 0, lam if i == 3 else 0]
        b_l = L_corr[i] - (r + c * x[3] + lam * x[4 + i])
        H.append(h_l)
        b.append(b_l)

    H = np.array(H)
    b = np.array(b)
    # 最小二乘
    dx = np.linalg.lstsq(H, b, rcond=None)[0]
    x += dx
    if np.linalg.norm(dx) < 1e-6:
        break

print("=== 浮点解（PPP）===")
print(f"位置: X={x[0]:.2f}, Y={x[1]:.2f}, Z={x[2]:.2f} m")
print(f"钟差: {x[3]:.6f} s")
print(f"模糊度: {x[4:]}")

# ---------------------- 3. 模糊度固定（PPP‑RTK核心） ----------------------
N_float = x[4:]
N_fixed = np.round(N_float)  # 简化：直接取整（实际用LAMBDA整数最小二乘）
print("\n=== 固定解（PPP‑RTK）===")
print(f"固定模糊度: {N_fixed}")

# 回代固定模糊度，重新解算位置
x[4:] = N_fixed
for _ in range(5):
    H = []
    b = []
    for i in range(4):
        Xi, Yi, Zi = sat[i]
        r = np.sqrt((Xi - x[0]) ** 2 + (Yi - x[1]) ** 2 + (Zi - x[2]) ** 2)
        # 仅位置+钟差
        h = [-(Xi - x[0]) / r, -(Yi - x[1]) / r, -(Zi - x[2]) / r, c]
        # 伪距+载波
        b_p = P_corr[i] - (r + c * x[3])
        b_l = L_corr[i] - (r + c * x[3] + lam * x[4 + i])
        H.append(h)
        b.append(b_p)
        H.append(h)
        b.append(b_l)
    H = np.array(H)
    b = np.array(b)
    dx = np.linalg.lstsq(H, b, rcond=None)[0]
    x[:4] += dx
    if np.linalg.norm(dx) < 1e-6:
        break

print(f"最终位置: X={x[0]:.2f}, Y={x[1]:.2f}, Z={x[2]:.2f} m")