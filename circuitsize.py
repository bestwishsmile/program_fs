# -*- coding: utf-8 -*-
 
import matplotlib.pyplot as plt
import numpy as np
#coding:utf-8
import matplotlib.pyplot as plt 
#解决中文显示问题
from matplotlib import rcParams

config = {
    "font.family":'serif',
    "font.size": 20,
    "mathtext.fontset":'stix',
    "font.serif": ['SimSun'],
}
rcParams.update(config) #chinese song english times new
plt.rcParams['xtick.direction'] = 'in' 
plt.rcParams['ytick.direction'] = 'in' 
plt.rcParams['font.sans-serif'] = ['simsun'] # 指定默认字体
plt.rcParams['axes.unicode_minus'] = False # 解决保存图像是负号'-'显示为方块的问题
# plt.rcParams['font.sas-serig']=['simfang']
# plt.rcParams['axes.unicode_minus']=False
#plt.figure(figsize=(8,5)) 
names = ['200', '400', '600', '800', '1000']
#plt.figure(figsize=(8,5))  
# plt.rcParams['font.sas-serig']=['simfang']
# plt.rcParams['axes.unicode_minus']=False
 
n_groups = 10
 
# means_men = (20, 35, 30, 35, 27)
 
# means_women = (25, 32, 34, 20, 25)
#ffd = (93,184,285,381,472)

 
sa = (0.0314607,0.0629213,0.0876404,0.110112,0.137079,0.166292,
      0.188764,0.211236,0.242697,0.260674
)


#sabf = (98,190,286,377,469)
 
 
fig, ax = plt.subplots()
 
index = np.arange(n_groups)
bar_width = 0.5
 
opacity = 0.8
error_config = {'ecolor': '0.3'}
#rects1 = ax.bar(index-bar_width, ffd, bar_width,
    
 #               alpha=opacity, color='orange',
  #              edgecolor='black',
   #             error_kw=error_config,
    #            label='[$\^b$,$\~{b}$]=[500,2000]',
     #           )
rects2 = ax.bar(index+0.85*bar_width, sa, bar_width,
                alpha=opacity, color='#6495ED',
                edgecolor='black',
                error_kw=error_config,
                label='[$\^b$,$\~{b}$]=[200,5000]')
#rects3 = ax.bar(index + bar_width, sabf, bar_width,
 #               alpha=opacity, color='r',
  #              edgecolor='black',
   #             error_kw=error_config,
    #            label='[$\^b$,$\~{b}$]=[100,10000]')
#rects4 = ax.bar(index + bar_width+ bar_width, sabf, bar_width,
 #               alpha=opacity, color='cornflowerblue',
  #              edgecolor='black',
   #             error_kw=error_config,
    #            label='[$\^b$,$\~{b}$]=[100,10000]')





plt.tick_params(labelsize=13)
ax.set_xticks(index + 9 * bar_width / 10)
ax.set_xticklabels(('50', '100', '150', '200', '250','300', '350', '400', '450', '500'))

font2 = { 'family' : 'Times New Roman',
'size'   : 25,
}
font1 = {
'size'   : 25,
}
#labels = ax.get_xticklabels() + ax.get_yticklabels() #设置字体
#[label.set_fontname('Times New Roman') for label in labels] #设置字体
#plt.legend(prop=font2,edgecolor='black',fancybox=False) # 让图例生效
labels = ax.get_xticklabels() + ax.get_yticklabels() #设置字体
[label.set_fontname('Times New Roman') for label in labels] #设置字体
#ax.legend(prop=font2)
plt.tick_params(labelsize=25)
plt.xlabel(u"node",font2)
plt.ylabel("circuit",font2)
#fig.subplots_adjust(right=0.9) 
#fig.tight_layout()
plt.subplots_adjust(bottom=0.15)
plt.savefig('result.png', dpi=200)
fig.set_size_inches(10,7)
#plt.title("Time in EncQS for different number of experts") #标题
#frameon=False 取消边框
plt.rcParams["axes.axisbelow"] = True
#ax.tick_params(top=True,labeltop=True,labelright = True)
ax.tick_params(top='off', bottom='off', left='off', right='off', labelleft='on', labelbottom='on')
opacity = 0.8
#leg =plt.legend(prop=font2,edgecolor='black',fancybox=False)
#label1, label2, label3,label4 = leg.get_texts()
#label2._fontproperties = label1._fontproperties.copy()
#label3._fontproperties = label1._fontproperties.copy()
#label4._fontproperties = label1._fontproperties.copy()
plt.show()
