import turtle

turtle.Screen().bgcolor("purple")

sc=turtle.Screen()
sc.setup(500,500)

turtle.title("My turtle Window")
board=turtle.Turtle()
board.fillcolor("pink")
board.begin_fill()
board.forward(50)
board.left(60)
board.forward(50)
board.left(60)
board.forward(50)
board.left(60)
board.forward(50)
board.left(60)
board.forward(50)
board.left(60)
board.forward(50)
board.end_fill()
turtle.mainloop()