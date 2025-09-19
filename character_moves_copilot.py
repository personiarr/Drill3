from pico2d import *

open_canvas()

grass = load_image('grass.png')
character = load_image('character.png')

# 사각형 경로 좌표
points = [
    (100, 100),
    (700, 100),
    (700, 500),
    (100, 500)
]

current = 0
x, y = 400, 90  # 캐릭터 시작 좌표 변경

while True:
    clear_canvas()
    grass.draw(400, 30)  # grass를 (400, 30)에 그림
    character.draw(x, y)
    update_canvas()
    next_point = (current + 1) % 4
    nx, ny = points[next_point]
    for i in range(0, 100, 2):
        x = points[current][0] + (points[next_point][0] - points[current][0]) * i / 100
        y = points[current][1] + (points[next_point][1] - points[current][1]) * i / 100
        clear_canvas()
        grass.draw(400, 30)
        character.draw(x, y)
        update_canvas()
        delay(0.01)
    current = next_point
    if get_events():
        break

close_canvas()
