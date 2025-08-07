import turtle
from turtle import *
from random import *

tim = Turtle()
colormode(255)
speed(0)

"""def randomColour():
    r = randint(1, 255)
    g = randint(1, 255)
    b = randint(1, 255)
    color = (r, g, b)
    return color
r = 100
for i in range(int(360/5)):
    tim.color(randomColour())
    tim.circle(r)
    tim.left(5)
turtle.mainloop()"""

import colorgram

rgb_colors = []
colors = colorgram.extract('image.jpg', 30)
for color in colors:
    r = color.rgb.r
    g = color.rgb.g
    b = color.rgb.b
    new_color = (r, g, b)
    rgb_colors.append(new_color)
i = 0
print(rgb_colors)
for color in rgb_colors:
    if i % 12 == 0 and i != 0:
        tim.right(90)
        tim.penup()
        tim.forward(30)
        tim.right(90)
        tim.forward(350)
        tim.right(180)
        tim.pendown()
    tim.dot(10,color)
    tim.penup()
    tim.forward(30)
    tim.pendown()
    i+=1
turtle.mainloop()