import turtle
import math
import random
class Player:
    def __init__(self):
        self.seen = {(0,0)}
        self.t = turtle.Turtle()
        self.screen = turtle.Screen()
        self.screen.listen()
        self.screen.onkeypress(self.left, "Left")
        self.screen.onkeypress(self.right, "Right")
        self.update()

    def left(self):
        self.t.left(15)

    def right(self):
        self.t.right(15)

    def update(self):
        self.t.forward(2)
        x, y = self.t.pos()
        pos = (round(x), round(y))
        self.seen.add(pos) 
        self.screen.update()
        self.screen.ontimer(self.update, 10)

class Bot:
    def __init__(self):
        self.seen = {(0,0)}
        self.t = turtle.Turtle()
        self.screen = turtle.Screen()
        self.t.pencolor("red")
        self.t.penup()
        self.t.goto(random.randint(-300, 300), random.randint(-300, 300))
        self.t.pendown()

    def follow(self,player):
        px, py = player.t.pos()
        bx, by = self.t.pos()
        dx = px - bx
        dy = py - by
        angle = math.atan2(dy, dx)
        self.t.setheading(math.degrees(angle))
        self.t.forward(1.2)
        self.screen.ontimer(lambda: self.follow(player), 10)

        if self.t.distance(player.t) < 10:
            self.t.pendown()
            print("Bot caught the player!")
            self.screen.bye()


if __name__ == "__main__":
    turtle.Screen().tracer(0)
    player = Player()
    bot = Bot()
    bot1 = Bot()
    bot2 = Bot()
    bot1.follow(player)
    bot2.follow(player)
    bot.follow(player)
    
    turtle.done()
