import turtle


def triangle(points, color):
    turtle.up()
    turtle.goto(points[0])
    turtle.fillcolor(color)
    turtle.begin_fill()
    turtle.pendown()
    for point in points:
        turtle.goto(point)
    turtle.goto(points[0])
    turtle.end_fill()


def plot_square(start_x, start_y, side_len, color_1, color_2, quarter):
    x_sign = -1 if quarter in [2, 3] else 1
    y_sign = -1 if quarter in [1, 2] else 1

    triangle([
        (start_x, start_y),
        (start_x + side_len * x_sign, start_y),
        (start_x, start_y + side_len * y_sign)
    ], color_1)

    triangle([
        (start_x + side_len * x_sign, start_y),
        (start_x + side_len * x_sign, start_y + side_len * y_sign),
        (start_x, start_y + side_len * y_sign)
    ], color_2)


def plotting():
    colors = {
        'синий': '#000095',
        'бирюзовый': '#BEEEEE',
        'голубой': '#85CEFA'
    }

    turtle.speed(0)
    turtle.tracer(0)
    turtle.pencolor('white')

    side = 300
    small_side = side / 3

    quarters = [2, 1, 3, 4]

    for q in quarters:
        start_y = side if q in [1, 2] else -side
        start_x = 0

        for i in range(3):
            for j in range(3):
                color_index = (i + j) % 4
                if color_index == 0:
                    c1, c2 = colors['бирюзовый'], colors['голубой']
                elif color_index == 1:
                    c1, c2 = colors['голубой'], colors['синий']
                elif color_index == 2:
                    c1, c2 = colors['синий'], colors['голубой']
                else:
                    c1, c2 = colors['голубой'], colors['бирюзовый']

                x = start_x + i * small_side * (-1 if q in [2, 3] else 1)
                y = start_y + j * small_side * (-1 if q in [1, 2] else 1)

                plot_square(x, y, small_side, c1, c2, q)

    turtle.update()
    turtle.done()


plotting()