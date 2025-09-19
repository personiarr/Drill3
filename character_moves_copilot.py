from pico2d import *
import math

open_canvas()

grass = load_image('grass.png')
character = load_image('character.png')

# 사각형 경로 좌표 (시작점과 끝점: 400, 90)
square_points = [
    (400, 90),
    (700, 100),
    (700, 500),
    (100, 500),
    (100, 100),
    (400, 90)
]

# 삼각형 경로 좌표 (시작점과 끝점: 400, 90)
triangle_points = [
    (400, 90),    # 시작점
    (700, 100),  # 오른쪽 꼭짓점
    (400, 500),  # 위쪽 꼭짓점
    (100, 100),  # 왼쪽 꼭짓점
    (400, 90)    # 시작점으로 복귀
]

# 원운동 파라미터
theta_step = 2  # 각도 증가 단위 (도)
radius = 200
center_x = 400
center_y = 90 + radius  # y=90에 접하는 원의 중심

while True:
    # 사각형 운동
    for side in range(len(square_points) - 1):
        x1, y1 = square_points[side]
        x2, y2 = square_points[side + 1]
        for i in range(0, 100, 2):
            x = x1 + (x2 - x1) * i / 100
            y = y1 + (y2 - y1) * i / 100
            clear_canvas()
            grass.draw(400, 30)
            character.draw(x, y)
            update_canvas()
            delay(0.01)
    delay(0.2)

    # 삼각형 운동
    for side in range(len(triangle_points) - 1):
        x1, y1 = triangle_points[side]
        x2, y2 = triangle_points[side + 1]
        for i in range(0, 100, 2):
            x = x1 + (x2 - x1) * i / 100
            y = y1 + (y2 - y1) * i / 100
            clear_canvas()
            grass.draw(400, 30)
            character.draw(x, y)
            update_canvas()
            delay(0.01)
    delay(0.2)

    # 원운동 (y=90에 접하는 원, 시작점과 끝점: 400, 90)
    # 1. 먼저 270도(아래쪽) 위치로 이동
    x = center_x + radius * math.cos(math.radians(270))
    y = center_y + radius * math.sin(math.radians(270))
    clear_canvas()
    grass.draw(400, 30)
    character.draw(x, y)
    update_canvas()
    delay(0.2)
    # 2. 270도에서 -90도까지 -5도씩(시계방향) 이동
    for degree in range(270, -91, -5):
        rad = math.radians(degree)
        x = center_x + radius * math.cos(rad)
        y = center_y + radius * math.sin(rad)
        clear_canvas()
        grass.draw(400, 30)
        character.draw(x, y)
        update_canvas()
        delay(0.01)
    # 마지막에 (400, 90)에서 멈춤
    clear_canvas()
    grass.draw(400, 30)
    character.draw(400, 90)
    update_canvas()
    delay(0.2)

close_canvas()
