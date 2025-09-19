from pico2d import *
import math
open_canvas()  # 캔버스를 먼저 엽니다

character = load_image('character.png')
grass = load_image('grass.png')


x = 400
y = 90


def move_ractangle():
    global x,y
    for i in range(400,801,5):
        x=i
        character.draw_now(x, y)
        grass.draw_now(400, 30)
        delay(0.01)
        clear_canvas_now()
    for i in range(90,600,5):
        y=i
        character.draw_now(x,y)
        grass.draw_now(400, 30)
        delay(0.01)
        clear_canvas_now()
    for i in range(800,-1,-5):
        x=i
        character.draw_now(x,y)
        grass.draw_now(400, 30)
        delay(0.01)
        clear_canvas_now()
    for i in range(600,89,-5):
        y=i
        character.draw_now(x,y)
        grass.draw_now(400, 30)
        delay(0.01)
        clear_canvas_now()
    for i in range(0,401,5):
        x=i
        character.draw_now(x,y)
        grass.draw_now(400, 30)
        delay(0.01)
        clear_canvas_now()
def move_triangle():
    global x,y
    for i in range(400,656,5):
        x=i
        character.draw_now(x,y)
        grass.draw_now(400, 30)
        delay(0.01)
        clear_canvas_now()
    for i in range(0,256,5):
        character.draw_now(x-i,y+(i*3**0.5/2))
        grass.draw_now(400, 30)
        delay(0.01)
        clear_canvas_now()
    for i in range(255,511,5):
        character.draw_now(x-i,y+((510-i)*3**0.5/2))
        grass.draw_now(400, 30)
        delay(0.01)
        clear_canvas_now()
    for i in range(145,401,5):
        x=i
        character.draw_now(x,y)
        grass.draw_now(400, 30)
        delay(0.01)
        clear_canvas_now()
def move_circle():
    global x,y
    for i in range(270,270-361,-5):
        x=400+210*math.cos(math.radians(i))
        y=300+210*math.sin(math.radians(i))
        character.draw_now(x,y)
        grass.draw_now(400, 30)
        delay(0.01)
        clear_canvas_now()
while True:
    move_ractangle()
    move_triangle()
    move_circle()

close_canvas()