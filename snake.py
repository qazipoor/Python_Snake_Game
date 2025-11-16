from turtle import Turtle

class Snake:
    def __init__(self, segments=3):
        self.body = []
        self.segments = segments

        # width and height in pixels
        self.width = 20
        self.height = 20

        # spacing between segments
        self.space = self.width


        # Creating initial snake body segments
        for i in range(segments):
            new_segment = Turtle(shape="square")
            new_segment.hideturtle()
            new_segment.penup()
            new_segment.color("white")
            new_segment.resizemode("user")
            new_segment.shapesize((self.width / 20), (self.height / 20))
            pos = i * self.space
            new_segment.goto(-pos, 0)
            new_segment.showturtle()
            self.body.append(new_segment)

        self.snake_head = self.body[0]


    def move(self):
        for index in range(len(self.body) - 1, 0, -1):
            last_position = self.body[index - 1].pos()

            current_segment = self.body[index]
            current_segment.goto(last_position)

        self.snake_head.forward(self.space)



