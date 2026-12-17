import pandas as pd
import matplotlib.pyplot as plt

# 设置中文字体
plt.rcParams['font.sans-serif'] = ['Microsoft YaHei', 'SimHei']
plt.rcParams['axes.unicode_minus'] = False

# 1. 创建24小时模拟交通流量数据
hours = list(range(24))

traffic_flow = [
    100, 60, 40, 30, 50, 120,
    400, 900, 1200, 800, 650, 700,
    750, 700, 650, 700, 900, 1300,
    1100, 800, 600, 450, 300, 150
]

# 2. 创建数据表
df = pd.DataFrame({
    '时间': hours,
    '交通流量': traffic_flow
})

# 3. 计算交通流量指标
total_flow = df['交通流量'].sum()
average_flow = df['交通流量'].mean()
peak_flow = df['交通流量'].max()
peak_hour = df.loc[df['交通流量'].idxmax(), '时间']

# 4. 输出分析结果
print("=" * 40)
print("城市道路交通流量分析系统 V1.0")
print("数据来源：模拟数据")
print("=" * 40)

print(f"全天交通量：{total_flow} 辆")
print(f"平均小时交通流量：{average_flow:.2f} 辆/h")
print(f"高峰小时交通量：{peak_flow} 辆")
print(f"高峰时段：{peak_hour}:00-{peak_hour + 1}:00")

# 5. 绘制交通流量变化曲线
fig, ax = plt.subplots(figsize=(12, 6))

ax.plot(
    hours,
    traffic_flow,
    color='#2563EB',
    linewidth=2.5,
    marker='o',
    markersize=6,
    label='小时交通流量'
)

# 填充曲线下方区域
ax.fill_between(
    hours,
    traffic_flow,
    color='#2563EB',
    alpha=0.12
)

# 标记最大交通流量
ax.scatter(
    peak_hour,
    peak_flow,
    color='#EF4444',
    s=100,
    zorder=5,
    label='高峰小时'
)

ax.annotate(
    f'峰值：{peak_flow} 辆/h',
    xy=(peak_hour, peak_flow),
    xytext=(peak_hour + 1, peak_flow + 100),
    arrowprops=dict(arrowstyle='->', color='red'),
    color='red',
    fontsize=11
)

# 添加平均交通流量参考线
ax.axhline(
    average_flow,
    color='#F59E0B',
    linestyle='--',
    label='平均交通流量'
)

# 设置图表样式
ax.set_title(
    '城市道路24小时交通流量变化特征（模拟数据）',
    fontsize=16,
    fontweight='bold',
    pad=18
)

ax.set_xlabel('时间（小时）', fontsize=12)
ax.set_ylabel('交通流量（辆/h）', fontsize=12)

ax.set_xticks(hours)
ax.set_ylim(0, 1600)
ax.grid(axis='y', linestyle='--', alpha=0.3)
ax.legend()

plt.tight_layout()

# 6. 保存图片和Excel数据
plt.savefig('traffic_flow.png', dpi=300)
df.to_excel('traffic_data.xlsx', index=False)

# 7. 显示图表
plt.show()