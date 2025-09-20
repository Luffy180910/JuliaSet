import numpy as np
import matplotlib.pyplot as plt
 
def julia_set(h, w, max_iter, c):
    # h: 图像高度像素
    # w: 图像宽度像素
    # max_iter: 最大迭代次数，增加其值可以获得更精细的细节，但计算时间加长
    # c: 朱利亚集合的复数参数
 
    # 创建复平面上的网格
    # np.ogrid 生成一个开放网格，比 np.mgrid 更内存效率
    # 1j 告诉 numpy 使用复数步长，从而创建复数网格
    y, x = np.ogrid[-1.4:1.4:h*1j, -2:2:w*1j]
    
    # 将 x 和 y 组合成复数平面
    z = x + y*1j
    
    # 初始化发散时间数组，全部设置为最大迭代次数
    divtime = max_iter + np.zeros(z.shape, dtype=int)
    
    for i in range(max_iter):
        # 应用朱利亚集合迭代公式
        z = z**2 + c
        
        # 检查哪些点发散（模大于2）
        # np.conj 计算复数的共轭，用于计算模的平方
        diverge = z*np.conj(z) > 2**2
        
        # 找出本次迭代新发散的点
        div_now = diverge & (divtime==max_iter)
        
        # 记录新发散点的发散时间
        divtime[div_now] = i
        
        # 将发散的点设置为2，防止溢出
        z[diverge] = 2
    
    return divtime
 
 
# 设置参数
h, w = 1000, 1500
max_iter = 100

# c = -0.4 + 0.6j
# 经典的"树枝状"朱利亚集合
# c = -0.8 + 0.156j
# 著名的"龙形"朱利亚集合
# c = -0.7269 + 0.1889j
# 复杂的螺旋结构
# c = 0.285 + 0.01j
# 精致的"雪花"图案
# c = -0.835 - 0.2321j
# "兔子"朱利亚集合
# c = -0.8 + 0.2j
# "海马"形状
# c = -0.75
# 对称的分形图案
# c = -0.1 + 0.651j
# 有趣的"爪形"结构
# c = -0.39054 - 0.58679j
# "树枝状"结构
c = 0.355534 - 0.337292j
# 复杂的分形结构

# 计算朱利亚集合
julia = julia_set(h, w, max_iter, c)
 
# 创建图像
fig, ax = plt.subplots(figsize=(12, 8))
#其中cmap='hot'，使用 'hot' 颜色映射来显示结果。还可选用如 'viridis'、'cool' 或 'plasma'
ax.imshow(julia, cmap='hot', extent=[-2, 2, -1.4, 1.4])
ax.set_title(f'Julia Set for c = {c}')
ax.set_xlabel('Re(z)')
ax.set_ylabel('Im(z)')

# 保存图像（可选）
plt.savefig('0.png', dpi=300, bbox_inches='tight')

# 显示图像
plt.show()
 
