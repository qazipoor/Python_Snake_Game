from turtle import Screen, Turtle
import random
import time

screen = Screen()
screen.tracer(0)
screen.setup(width=600, height=600)
screen.bgcolor("black")
screen.title("Python Snake Game")

body = []
colors = ["red", "green", "blue"]

# width in pixels
width = 20
# height in pixels
height = 20

space = width

# Creating initial snake body segments
def create_snake():
    for i in range(len(colors)):
        new_segment = Turtle(shape="square")
        new_segment.hideturtle()
        new_segment.penup()
        new_segment.color(colors[i])
        new_segment.resizemode("user")
        new_segment.shapesize((width / 100) * 5, (height / 100) * 5)
        pos = i * space
        new_segment.back(pos)
        new_segment.showturtle()
        body.append(new_segment)

create_snake()

continue_game = True

snake_head = body[0]

while continue_game:
    screen.update()
    time.sleep(0.3)


    for index in range(len(body) - 1, 0, -1):
        last_position = body[index - 1].pos()

        current_segment = body[index]
        current_segment.goto(last_position)

    snake_head.forward(space)

screen.exitonclick()