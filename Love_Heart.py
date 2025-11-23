import turtle
import turtle as t

# 布置画布和设置画笔配置
t.setup(width=800, height=500)  # 窗口（画布）大小
t.color('pink', 'pink')  # 画笔填充颜色
t.pensize(3)  # 画笔粗细
t.speed(1)  # 描绘速度

# 开始画
t.begin_fill()  # 开始填充颜色
t.up()  # 提笔
t.goto(0, -100)  # 移动画笔到指定坐标
t.down()  # 下笔
t.left(45)  # 笔向向左45度
t.forward(200)  # 画出长度为200的直线
t.circle(100, 180)  # 绘制直径为100，角度为180度的半圆
t.right(90)  # 笔向向右90度
t.circle(100, 180)  # 绘制直径为100，角度为180度的半圆
t.forward(200)  # 画出长度为200的直线
t.end_fill()  # 结束填充颜色

# 写文字
t.up()  # 提笔
t.goto(-120, -120)  # 移动画笔到指定坐标
t.down()  # 下笔
t.write('祝丹虹', move=False, align='center', font=('仿宋', 20, 'normal'))  # 文字可以随意调整，align是对齐方式,font是字体和字号
t.up()  # 提笔
t.goto(120, -120)  # 移动画笔到指定坐标
t.down()  # 下笔
t.write('小年快乐！', move=False, align='center', font=('仿宋', 20, 'normal'))

# 点击后才退出
t.exitonclick()
