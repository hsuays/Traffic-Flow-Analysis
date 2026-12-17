# 🚦 Traffic Flow Analysis

![Python](https://img.shields.io/badge/Python-3.13-blue)
![Pandas](https://img.shields.io/badge/Pandas-Data%20Analysis-green)
![Matplotlib](https://img.shields.io/badge/Matplotlib-Visualization-orange)
![Version](https://img.shields.io/badge/Version-1.0-brightgreen)

### 基于 Python 的城市道路交通流数据分析与可视化系统

Urban Traffic Flow Analysis and Visualization

## 📖 项目简介

本项目基于交通工程理论，利用 Python 对城市道路交通流量的时间分布特征进行分析，探索交通流变化规律，为后续交通规划与交通管理研究提供基础。

当前版本采用24小时模拟交通数据，后续计划引入真实交通调查数据。

## 📊 可视化成果

![交通流量分析图](traffic_flow.png)

## 📈 分析结果

| 评价指标 | 分析结果 |
|---|---|
| 全天交通量 | 13450 辆 |
| 平均小时交通流量 | 560.42 辆/h |
| 早高峰时段 | 08:00—09:00 |
| 晚高峰时段 | 17:00—18:00 |
| 最大小时交通量 | 1300 辆 |
| 最小小时交通量 | 30 辆 |
| 高峰小时交通量占比 | 9.67% |

模拟数据呈现明显的早晚双峰特征，晚高峰交通量比早高峰高约8.33%。

## 🛠️ 技术栈

| 技术 | 用途 |
|---|---|
| Python | 程序开发 |
| Pandas | 数据处理与统计 |
| Matplotlib | 数据可视化 |
| OpenPyXL | Excel数据导出 |
| Git | 版本管理 |

## 📐 理论基础

### 平均小时交通流量

$$
\bar{Q}=\frac{\sum_{i=1}^{24}Q_i}{24}
$$

### 高峰小时交通量占全天比例

$$
K=\frac{Q_{max}}{Q_{day}}\times100\%
$$

其中：

- $Q_i$ 为第 i 小时交通量
- $Q_{max}$ 为最大小时交通量
- $Q_{day}$ 为全天交通量

## 📁 项目文件

| 文件 | 说明 |
|---|---|
| main.py | 主程序 |
| traffic_data.xlsx | 模拟交通数据 |
| traffic_flow.png | 分析结果图 |
| requirements.txt | 环境依赖清单 |
| README.md | 项目说明 |

## 🚀 快速运行

克隆项目：

```bash
git clone https://github.com/hsuays/Traffic-Flow-Analysis.git
cd Traffic-Flow-Analysis
```

安装依赖：

```bash
python -m pip install -r requirements.txt
```

运行程序：

```bash
python main.py
```

## 🗺️ 开发计划

- [x] 24小时交通流量数据统计
- [x] 全天高峰小时自动识别
- [x] 交通流量可视化
- [x] Excel数据导出
- [ ] 早晚高峰分别自动识别
- [ ] 真实交通数据集分析
- [ ] 高峰小时系数（PHF）计算
- [ ] 流量、速度、密度关系分析
- [ ] 机器学习交通流预测
- [ ] 交互式数据分析网页

## 👨‍💻 作者

**hsuays**

Transportation Engineering | 交通工程

GitHub: https://github.com/hsuays