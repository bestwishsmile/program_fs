# -*- coding: utf-8 -*-

import matplotlib.pyplot as plt
import numpy as np
# coding:utf-8
import matplotlib.pyplot as plt
# 解决中文显示问题
from matplotlib import rcParams

config = {
    "font.family": 'serif',
    "font.size": 20,
    "mathtext.fontset": 'stix',
    "font.serif": ['SimSun'],
}
rcParams.update(config)  # chinese song english times new
plt.rcParams['xtick.direction'] = 'in'
plt.rcParams['ytick.direction'] = 'in'
plt.rcParams['font.sans-serif'] = ['simsun']  # 指定默认字体
plt.rcParams['axes.unicode_minus'] = False  # 解决保存图像是负号'-'显示为方块的问题

# plt.rcParams['font.sas-serig']=['simfang']
# plt.rcParams['axes.unicode_minus']=False

n_groups = 5

# means_men = (20, 35, 30, 35, 27)

# means_women = (25, 32, 34, 20, 25)
sa = (4358000, 44819544, 1330949688, 6837919792, 34173752088)
sabf = (10759280, 106569592, 3028476088, 15333572592, 75742894072)
ffd = (30965368, 174962640, 4864137648, 24445522168, 120032185488)
fig, ax = plt.subplots()
# plt.figure(figsize=(8,5))
index = np.arange(n_groups)
bar_width = 0.3

opacity = 0.8
error_config = {'ecolor': '0.3'}

rects1 = ax.bar(index, sa, bar_width,
                alpha=opacity, color='steelblue',
                edgecolor='black',
                error_kw=error_config,
                label='$\mathregular{20\%}$')

rects2 = ax.bar(index + bar_width, sabf, bar_width,
                alpha=opacity, color='chocolate',
                edgecolor='black',
                error_kw=error_config,
                label='$\mathregular{40\%}$')

rects3 = ax.bar(index + bar_width + bar_width, ffd, bar_width,
                alpha=opacity, color='maroon',
                edgecolor='black',
                error_kw=error_config,
                label='$\mathregular{60\%}$',
                )

plt.tick_params(labelsize=20)
ax.set_xticks(index + 3 * bar_width / 3)
ax.set_xticklabels(('2\^10', '4096', '65536', '262144', '1048576'))






font2 = { 'family' : 'Times New Roman',
'size'   : 18,
}
font1 = {
'size'   : 20,
}
labels = ax.get_xticklabels() + ax.get_yticklabels()  # 设置字体
[label.set_fontname('Times New Roman') for label in labels] #设置字体
ax.legend(prop=font2)
plt.tick_params(labelsize=18)
plt.subplots_adjust(bottom=0.15)
plt.xlabel(u"节点数量", font1)
plt.ylabel(u"电路大小", font1)

# fig.tight_layout()
plt.savefig('result.png', dpi=200)
plt.show()
