import random
win_condition = [[1,2,3],[4,5,6],[7,8,9],[1,4,7],[2,5,8],[3,6,9],[1,5,9],[7,5,3]]
game = []

def win(num):
  for i in win_condition:
     if all(n in num for n in i):
        return True
  return False

def AI():
    ai_move, human_move = game[1::2], game[0::2]
    open_square = [n for n in range(1,10) if n not in game]
    for i in open_square:
       if win(ai_move + [i]):
          if win(ai_move) and open_square == []:
             print(i)
             print("AI wins")
             return False
          if win(ai_move):
             print(i)
             print("AI wins")
             return False
          return i
    for i in open_square:
       if win(human_move + [i]):
          if open_square == [] and win(human_move):
             print(i)
             print("You win")
             return False
          if win(human_move):
            print(i)
            print("you wins")
            return False
          return i
    if open_square == []:
           print("Tie")
           return False
    
    return 5 if 5 in open_square else random.choice(open_square)

Gaming = True
while Gaming:
   print("|1|2|3|")
   print("|4|5|6|")
   print("|7|8|9|")
   user_input = input("Enter a number from 1-9: \n ==> ")
   user_input = int(user_input)
   if user_input in game:
      print("That number is already taken, please choose another number")
      continue
   game.append(user_input)
   val = AI()
   if val == False:
      Gaming = False
      break
   print(val)
   game.append(val)
