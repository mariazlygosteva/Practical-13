import turtle
import random

screen = turtle.Screen()
screen.bgcolor("#0a0a2a")
screen.setup(1000, 800)
screen.tracer(0)

building_colors = ["#404040", "#454545", "#505050", "#555555"]
roof_color = "#0a0a0a"
window_colors = ["#ffd700", "#ffaa00", "#ffff00", "#ffcc00"]
moon_color = "#f0f0f0"


def draw_stars(num_stars=250):
    stars = turtle.Turtle()
    stars.speed(0)
    stars.color("white")
    stars.penup()
    stars.hideturtle()

    for _ in range(num_stars):
        x = random.randint(-480, 480)
        y = random.randint(-300, 350)
        size = random.uniform(0.5, 2)

        if random.random() > 0.7:
            size *= 1.5

        stars.goto(x, y)
        stars.dot(size * 2, "white")


def draw_moon():
    moon = turtle.Turtle()
    moon.speed(0)
    moon.color(moon_color)
    moon.penup()
    moon.hideturtle()

    # Основной круг луны
    moon.goto(350, 250)
    moon.begin_fill()
    moon.circle(50)
    moon.end_fill()

    moon.color("#0a0a2a")
    moon.goto(375, 265)
    moon.begin_fill()
    moon.circle(40)
    moon.end_fill()


def draw_chimney(x, y, width, roof_height):
    chimney = turtle.Turtle()
    chimney.speed(0)
    chimney.penup()
    chimney.hideturtle()
    chimney.color("#000000")

    if random.random() > 0.5:
        chimney_width = random.randint(8, 15)
        chimney_height = random.randint(30, 50)

        side = random.choice(["left", "right"])

        min_left = 5
        max_left = max(min_left + 1, int(width * 0.3) - chimney_width)
        min_right = max(int(width * 0.7), min_left)
        max_right = max(min_right + 1, int(width * 0.9) - chimney_width)

        if side == "left" and min_left <= max_left:
            chimney_x = x + random.randint(min_left, max_left)
        elif side == "right" and min_right <= max_right:
            chimney_x = x + random.randint(min_right, max_right)
        else:
            return

        chimney.goto(chimney_x, y)
        chimney.begin_fill()
        for _ in range(2):
            chimney.forward(chimney_width)
            chimney.left(90)
            chimney.forward(chimney_height)
            chimney.left(90)
        chimney.end_fill()

        if random.random() > 0.7:
            chimney_width2 = random.randint(6, 12)
            chimney_height2 = random.randint(25, 45)

            side2 = "right" if side == "left" else "left"

            min_left2 = 5
            max_left2 = max(min_left2 + 1, int(width * 0.3) - chimney_width2)
            min_right2 = max(int(width * 0.7), min_left2)
            max_right2 = max(min_right2 + 1, int(width * 0.9) - chimney_width2)

            if side2 == "left" and min_left2 <= max_left2:
                chimney_x2 = x + random.randint(min_left2, max_left2)
            elif side2 == "right" and min_right2 <= max_right2:
                chimney_x2 = x + random.randint(min_right2, max_right2)
            else:
                return

            min_distance = 20
            if abs(chimney_x2 - chimney_x) > min_distance:
                chimney.goto(chimney_x2, y)
                chimney.begin_fill()
                for _ in range(2):
                    chimney.forward(chimney_width2)
                    chimney.left(90)
                    chimney.forward(chimney_height2)
                    chimney.left(90)
                chimney.end_fill()


def draw_building(x, width, height, layer):
    building = turtle.Turtle()
    building.speed(0)
    building.penup()
    building.hideturtle()

    color = random.choice(building_colors)
    building.color(color)
    building.goto(x, -400)
    building.begin_fill()
    for _ in range(2):
        building.forward(width)
        building.left(90)
        building.forward(height)
        building.left(90)
    building.end_fill()

    roof_height = random.randint(int(width * 0.3), int(width * 0.6))
    draw_chimney(x, -400 + height, width, roof_height)

    draw_triangle_roof(building, x, -400 + height, width, roof_height)

    draw_windows(building, x, -400, width, height)

    draw_roof_window(building, x, -400 + height, width, roof_height)


def draw_triangle_roof(turtle_obj, x, y, width, roof_height):
    turtle_obj.color(roof_color)
    turtle_obj.goto(x, y)
    turtle_obj.begin_fill()

    turtle_obj.goto(x + width / 2, y + roof_height)
    turtle_obj.goto(x + width, y)
    turtle_obj.goto(x, y)

    turtle_obj.end_fill()


def draw_roof_window(turtle_obj, x, y, width, roof_height):
    window = turtle.Turtle()
    window.speed(0)
    window.penup()
    window.hideturtle()

    window_size = min(12, max(5, roof_height // 6))

    window_y = y + roof_height // 3

    window.goto(x + width / 2, window_y)

    window.color(random.choice(window_colors))

    window.begin_fill()
    window.circle(window_size)
    window.end_fill()


def draw_windows(turtle_obj, x, y, width, height):
    window = turtle.Turtle()
    window.speed(0)
    window.penup()
    window.hideturtle()

    max_rows = random.randint(3, 6)
    max_cols = random.randint(2, 4)

    start_x = x + width * 0.1
    start_y = y + height * 0.1

    available_width = width * 0.8
    available_height = height * 0.8

    horizontal_gap = available_width / max_cols
    vertical_gap = available_height / max_rows

    for row in range(max_rows):
        for col in range(max_cols):
            window_size = random.randint(int(min(horizontal_gap, vertical_gap) * 0.4),
                                         int(min(horizontal_gap, vertical_gap) * 0.8))

            current_x = start_x + col * horizontal_gap + (horizontal_gap - window_size) / 2
            current_y = start_y + row * vertical_gap + (vertical_gap - window_size) / 2

            if random.random() > 0.4:
                window.color(random.choice(window_colors))
            else:
                window.color("#1a1a1a")

            window.goto(current_x, current_y)
            window.begin_fill()
            for _ in range(4):
                window.forward(window_size)
                window.left(90)
            window.end_fill()


def draw_city():
    draw_stars(300)
    draw_moon()

    x_position = -480
    while x_position < 480:
        width = random.randint(60, 100)
        height = random.randint(500, 600)

        if x_position + width > 480:
            width = 480 - x_position

        draw_building(x_position, width, height, 3)

        gap = random.randint(5, 15)
        x_position += width + gap

    x_position = -480
    while x_position < 480:
        width = random.randint(80, 130)
        height = random.randint(350, 450)

        if x_position + width > 480:
            width = 480 - x_position

        draw_building(x_position, width, height, 2)

        gap = random.randint(5, 20)
        x_position += width + gap

    x_position = -480
    while x_position < 480:
        width = random.randint(100, 160)
        height = random.randint(200, 300)

        if x_position + width > 480:
            width = 480 - x_position

        draw_building(x_position, width, height, 1)

        gap = random.randint(5, 25)
        x_position += width + gap


def main():
    draw_city()
    screen.update()
    turtle.done()


if __name__ == "__main__":
    main()