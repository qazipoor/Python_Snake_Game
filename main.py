from turtle import Screen, Turtle

screen = Screen()
screen.setup(width=600, height=600)
screen.bgcolor("black")
screen.title("Python Snake Game")

move_speed = 5
body = []

# width in pixels
width = 20
# height in pixels
height = 20

# Creating initial snake body segments
def create_body():
    space = width
    for i in range(3):
        segment = Turtle(shape="square")
        segment.hideturtle()
        segment.penup()
        segment.color("white")
        segment.resizemode("user")
        segment.shapesize((width / 100) * 5, (height / 100) * 5)
        pos = i * space
        segment.back(pos)
        segment.showturtle()
        body.append(segment)

create_body()

continue_game = True

while continue_game:
    for turtle in body:
        turtle.forward(move_speed)




screen.exitonclick()