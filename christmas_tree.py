"""
Animated Christmas Tree
Run: python christmas_tree.py
Uses only the standard library (turtle). Close the window to quit.
"""
import turtle
import random

W, H = 700, 800

screen = turtle.Screen()
screen.setup(W, H)
screen.bgcolor("#0b1026")
screen.title("Merry Christmas!")
screen.tracer(0)  # we control redraws for smooth animation

# ---------- static drawing pen ----------
pen = turtle.Turtle(visible=False)
pen.speed(0)
pen.penup()


def triangle(cx, base_y, width, height, color):
    pen.goto(cx - width / 2, base_y)
    pen.color("#06361b", color)
    pen.pensize(2)
    pen.begin_fill()
    pen.pendown()
    pen.goto(cx + width / 2, base_y)
    pen.goto(cx, base_y + height)
    pen.goto(cx - width / 2, base_y)
    pen.end_fill()
    pen.penup()


def rect(x, y, w, h, color):
    pen.goto(x, y)
    pen.color(color, color)
    pen.begin_fill()
    pen.pendown()
    for d in (w, h, w, h):
        pen.forward(d)
        pen.left(90)
    pen.end_fill()
    pen.penup()


def star_shape(t, size):
    for _ in range(5):
        t.forward(size)
        t.right(144)


# ground / snow hill
pen.goto(0, -420)
pen.color("#e8f1ff", "#e8f1ff")
pen.begin_fill()
pen.circle(520)
pen.end_fill()

# trunk
rect(-25, -250, 50, 60, "#5a3a1e")

# three layered tiers (bottom to top)
tiers = [
    (0, -230, 340, 170, "#0f7a3a"),
    (0, -130, 270, 150, "#14924a"),
    (0, -40, 200, 130, "#1aad58"),
    (0, 40, 130, 110, "#22c768"),
]
for cx, by, w, h, c in tiers:
    triangle(cx, by, w, h, c)

# ---------- ornaments (static balls) ----------
ball_colors = ["#ff3b3b", "#ffd23f", "#3bb6ff", "#ff8fd1", "#ffffff"]
ball_spots = [
    (-90, -200), (70, -190), (-20, -170), (110, -215), (-130, -215),
    (-60, -100), (50, -95), (95, -105), (-100, -110), (0, -70),
    (-40, -10), (45, -5), (0, 30), (-25, 75), (25, 80),
]
for x, y in ball_spots:
    pen.goto(x, y)
    pen.dot(16, random.choice(ball_colors))

# ---------- twinkling lights ----------
lights = []
light_spots = [
    (-150, -225), (-110, -190), (-70, -150), (-30, -120),
    (150, -225), (110, -190), (70, -150), (30, -120),
    (-100, -85), (-60, -45), (-20, -15),
    (100, -85), (60, -45), (20, -15),
    (-55, 25), (-25, 55), (55, 25), (25, 55),
    (0, 125), (-20, 100), (20, 100),
]
light_colors = ["#fff3a0", "#ff6b6b", "#7dd3fc", "#c4b5fd", "#86efac"]
for x, y in light_spots:
    t = turtle.Turtle(visible=False)
    t.penup()
    t.goto(x, y)
    lights.append((t, random.choice(light_colors), random.random() * 6.28))

# ---------- star on top ----------
star = turtle.Turtle(visible=False)
star.penup()
star.speed(0)

# ---------- greeting ----------
text = turtle.Turtle(visible=False)
text.penup()
text.color("#fd0000")
text.goto(0, -340)
text.write("Merry Christmas!", align="center", font=("Georgia", 34, "bold italic"))

# ---------- snow ----------
snow = []
for _ in range(90):
    s = turtle.Turtle(visible=False)
    s.penup()
    s.speed(0)
    x = random.randint(-W // 2, W // 2)
    y = random.randint(-H // 2, H // 2)
    size = random.choice([3, 4, 5, 6])
    speed = random.uniform(1, 3.2)
    drift = random.uniform(-0.6, 0.6)
    snow.append([s, x, y, size, speed, drift])

# ---------- animation loop ----------
frame = 0


def draw_star(scale):
    star.clear()
    star.penup()
    star.goto(-22 * scale, 148)
    star.setheading(72)
    star.color("#ffe066", "#ffd23f")
    star.begin_fill()
    star.pendown()
    star_shape(star, 46 * scale)
    star.end_fill()
    star.penup()


def tick():
    global frame
    frame += 1

    # star pulse
    scale = 1 + 0.12 * ((frame % 30) / 30 if (frame % 60) < 30 else 1 - (frame % 30) / 30)
    draw_star(scale)

    # lights blink
    for t, color, phase in lights:
        t.clear()
        on = ((frame // 8) + int(phase * 3)) % 3 != 0
        t.dot(11 if on else 5, color if on else "#3a3a3a")

    # snow fall
    for item in snow:
        s, x, y, size, speed, drift = item
        s.clear()
        y -= speed
        x += drift
        if y < -H // 2:
            y = H // 2
            x = random.randint(-W // 2, W // 2)
        item[1], item[2] = x, y
        s.goto(x, y)
        s.dot(size, "white")

    screen.update()
    screen.ontimer(tick, 40)  # ~25 fps


tick()
screen.mainloop()