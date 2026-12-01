import random

1,2,3
4,5,6
7,8,9

win_condition = [[1,2,3],[4,5,6],[7,8,9],[1,4,7],[2,5,8],[3,6,9],[1,5,9],[7,5,3]]
game = []
fail = []

def win(num):
  for i in win_condition:
     if all(n in num for n in i):
        return True
  return False

def AI():
    tictac = [x for x in game]
    ai_move, human_move = game[1::2], game[0::2]
    open_square = [ n for n in range(1,10) if n not in game]

    for i in open_square:
       if win(ai_move + [i]):
          if win(ai_move):
             print("AI wins")
          return i
    for i in open_square:
       if win(human_move + [i]):
          return i
    for i in open_square:
       return 5
    
    return random.choice(open_square)


userinput =int(input("Enter number 1 through 9\n"))
game.append(userinput)
val = AI()
print(val)
game.append(val)
userinput =int(input("Enter number 1 through 9\n"))
game.append(userinput)
val = AI()
print(val)
game.append(val)
userinput =int(input("Enter number 1 through 9\n"))
game.append(userinput)
val = AI()
print(val)
game.append(val)
userinput =int(input("Enter number 1 through 9\n"))
game.append(userinput)
val = AI()
print(val)
game.append(val)
'''
1,2,3
4,5,6,
7,8,9
'''
