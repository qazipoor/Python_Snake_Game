from turtle import Screen, Turtle

screen = Screen()
screen.setup(width=600, height=600)
screen.bgcolor("black")
screen.title("Python Snake Game")

# Initial tails
tails = 3

turtles = []

# width in pixels
width = 40
# height in pixels
height = 40

# Creating initial snake body
def create_tail():
    space = width
    for i in range(tails):
        turtle = Turtle(shape="square")
        turtle.hideturtle()
        turtle.penup()
        turtle.color("white")
        turtle.resizemode("user")
        turtle.shapesize((width / 100) * 5, (height / 100) * 5)
        pos = i * space
        turtle.back(pos)
        turtle.showturtle()
        turtles.append(turtle)

create_tail()





screen.exitonclick()