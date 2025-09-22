import pandas as pd
import matplotlib.pyplot as plt
import re
import numpy as np

# 使用原始字符串处理文件路径
file_path = r'C:\Users\123\Desktop\华为杯\F题\赛题F江南古典园林美学特征建模附件资料\1. 拙政园\4-拙政园数据坐标.xlsx'
sheet_name = '半开放建筑'

try:
    # 读取Excel文件
    df = pd.read_excel(file_path, sheet_name=sheet_name, header=None)

    # B列是第2列（索引为1）
    b_column_data = df.iloc[:, 1].dropna()

    # 提取坐标
    x_coords = []
    y_coords = []

    for coord in b_column_data:
        # 从字符串中提取数字
        numbers = re.findall(r'-?\d+\.\d+', str(coord))
        if len(numbers) >= 2:
            x_coords.append(float(numbers[0]))
            y_coords.append(float(numbers[1]))

    # 创建图表
    plt.figure(figsize=(14, 12))
    plt.scatter(x_coords, y_coords, s=3, alpha=0.6, c='blue', edgecolors='none')
    plt.title('拙政园半开放建筑坐标分布图', fontsize=16)
    plt.xlabel('X坐标 (mm)', fontsize=12)
    plt.ylabel('Y坐标 (mm)', fontsize=12)
    plt.grid(True, alpha=0.3)
    plt.axis('equal')  # 保持纵横比一致

    # 添加统计信息
    plt.text(0.02, 0.98,
             f'总点数: {len(x_coords)}\nX范围: {min(x_coords):.0f} - {max(x_coords):.0f}\nY范围: {min(y_coords):.0f} - {max(y_coords):.0f}',
             transform=plt.gca().transAxes, verticalalignment='top',
             bbox=dict(boxstyle='round', facecolor='wheat', alpha=0.8))

    plt.tight_layout()
    plt.show()

except FileNotFoundError:
    print("错误：找不到文件，请检查文件路径是否正确")
    print("当前路径:", file_path)
except Exception as e:
    print(f"读取文件时发生错误: {e}")