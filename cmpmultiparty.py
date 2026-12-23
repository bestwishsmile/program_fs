# -*- coding: utf-8 -*-
import matplotlib.pyplot as plt
import numpy as np
from matplotlib import rcParams
from PIL import Image

# 中文+字体配置
config = {
    "font.family": 'serif',
    "font.size": 20,
    "mathtext.fontset": 'stix',
    "font.serif": ['SimSun'],
}
rcParams.update(config)

plt.rcParams['xtick.direction'] = 'in'
plt.rcParams['ytick.direction'] = 'in'
plt.rcParams['font.sans-serif'] = ['simsun']
plt.rcParams['axes.unicode_minus'] = False

names = [' ', '50', '100', '150', '200', '250', '300', '350', '400', '450', '500']
x = range(len(names))
y = [0,12.01,13.58,14.10,14.23,15.01,15.35,	15.78,	16.65,	17.01,	17.34
]
y1 = [0,17.65,20.56,21.98,22.32,23.16,	23.68,	24.03,	24.95,	25.12,	26.32
]
y2 = [0,23.96,25.15,26.87,	27.89,	28.98,	30.96,	31.79,	32.96,	33.78,	34.67
]

fig, ax = plt.subplots(figsize=(10, 7))
plt.ylim(0, 35)

plt.plot(x, y, color='blue', linewidth=3, marker='o', mec='black', mfc='w', ms=10, label='3 parties')
plt.plot(x, y1, color='limegreen', linewidth=3, marker='*', mec='limegreen', mfc='w', ms=12, label='4 parties')
plt.plot(x, y2, color='r', linewidth=3, marker='D', mec='r', mfc='w', ms=10, label='5 parties')

font2 = {'family': 'Times New Roman', 'size': 25}
font1 = {'family': 'Times New Roman', 'size': 25}

# 坐标轴刻度字体
labels = ax.get_xticklabels() + ax.get_yticklabels()
for label in labels:
    label.set_fontname('Times New Roman')

# 只保留一次图例，不加粗
leg = plt.legend(prop=font2, edgecolor='black', fancybox=False)

plt.tick_params(labelsize=25)
plt.xticks(x, names)
plt.margins(0)
plt.subplots_adjust(bottom=0.15)
plt.xlabel("The number of data items", font1)
plt.ylabel("The computation overhead (s)", font1)

plt.rcParams["axes.axisbelow"] = True
ax.tick_params(top='off', bottom='off', left='off', right='off', labelleft='on', labelbottom='on')

plt.savefig("vector_plot.pdf")
plt.show()
