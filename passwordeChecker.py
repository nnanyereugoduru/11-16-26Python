import random

class Password:
    def __init__(self, password="abcdse!21@"):
        self.password = password
        self.scrambleNumber = random.randint(0,100)
    def __str__(self):
        return self.password
    def isValid(self):
        hasUpper = False
        hasLower = False
        hasNumber = False
        hasSpecial = any(not c.isalnum() for c in self.password)
        
        for char in self.password:
            if char.isupper():
                hasUpper = True
            elif char.islower():
                hasLower = True
            elif char.isdigit():
                hasNumber = True
        
        return hasUpper and hasLower and hasNumber and hasSpecial

    def Scrambler(self):
        scrambled = ''.join(chr(ord(c) + self.scrambleNumber) for c in self.password)
        self.password = scrambled

    def deScramble(self):
        unscrambled = ''.join(chr(ord(c) - self.scrambleNumber) for c in self.password)
        return unscrambled
    def showScrambleValue(self):
        return self.scrambleNumber


def main():
    a = Password("mY12xt0@")
    print(a.isValid())
    a.Scrambler()
    print(a)
    print(a.deScramble())

if __name__ == "__main__":
    main()