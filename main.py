from turtle import Screen
from snake import Snake
import time

screen = Screen()
screen.tracer(0)
screen.setup(width=600, height=600)
screen.bgcolor("black")
screen.title("Python Snake Game")

snake = Snake()

continue_game = True

while continue_game:
    screen.update()
    time.sleep(0.3)

    snake.move()

screen.exitonclick()