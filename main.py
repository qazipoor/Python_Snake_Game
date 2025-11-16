from turtle import Screen
from snake import Snake
import time

screen = Screen()
screen.tracer(0)
screen.setup(width=600, height=600)
screen.bgcolor("black")
screen.title("Python Snake Game")

snake = Snake(width=10, height=10)

screen.listen()
screen.onkey(snake.left, "Left")
screen.onkey(snake.up, "Up")
screen.onkey(snake.right, "Right")
screen.onkey(snake.down, "Down")

continue_game = True

while continue_game:
    screen.update()
    time.sleep(0.1)

    snake.move()

screen.exitonclick()