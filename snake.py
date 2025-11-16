from turtle import Turtle

LEFT = 180
UP = 90
RIGHT = 0
DOWN = 270


class Snake:
    def __init__(self, width=20, height=20, segments=3):
        self.body = []
        self.segments = segments
        self.snake_head = None

        # width and height in pixels
        self.width = width
        self.height = height

        # spacing between segments
        self.space = self.width

        # auto create snake
        self.create_snake()


    def create_snake(self):
        # Creating initial snake body segments
        for i in range(self.segments):
            new_segment = Turtle(shape="square")
            new_segment.hideturtle()
            new_segment.penup()
            new_segment.color("white")
            new_segment.resizemode("user")
            new_segment.shapesize((self.width / 20), (self.height / 20))

            # place segments behind the head
            new_segment.goto(i * -self.space, 0)
            new_segment.showturtle()

            self.body.append(new_segment)

        self.snake_head = self.body[0]


    def move(self):
        for index in range(len(self.body) - 1, 0, -1):
            x_pos, y_pos = self.body[index - 1].pos()

            current_segment = self.body[index]
            current_segment.goto(x_pos, y_pos)

        self.snake_head.forward(self.space)

    def left(self):
        if self.snake_head.heading() != RIGHT:
            self.snake_head.setheading(LEFT)

    def up(self):
        if self.snake_head.heading() != DOWN:
            self.snake_head.setheading(UP)


    def right(self):
        if self.snake_head.heading() != LEFT:
            self.snake_head.setheading(RIGHT)


    def down(self):
        if self.snake_head.heading() != UP:
            self.snake_head.setheading(DOWN)





