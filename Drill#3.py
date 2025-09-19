from pico2d import *

character = load_image('character.png')
grass = load_image('grass.png')

open_canvas(800,600)

x = 400
y = 90

while True:
    character.draw_now(x,y)
    grass.draw_now(x,y)
    move_ractangle()
    move_triangle()
    move_circle()




close_canvas()