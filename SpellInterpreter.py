import random
import math

# example: v1020-23-1
# power will be assisted by initial string v-variable , c-constant

class SpellInterpreter:
    def read_spell(self,spell):
        self.spell = spell
        parts = spell.split("-")
        if len(parts) == 3:
            self.value = parts[0]
            self.spell_type = int(parts[1])
            self.purpose = int(parts[2])
            print("read successfull")
            self.interpret_spell()
        else:
            raise ValueError("Invalid spell format")
    def interpret_spell(self):
        if self.value.startswith("v"):
            self.value = int(self.value[1:])
            print("variable", self.value)
        elif self.value.startswith("c"):
            self.value2 = int(self.value[1:])
        else:
            raise ValueError("Invalid value format")
        
        if self.spell_type in range(1,40):
            print("Fire spell")
        elif self.spell_type in range(41,80):
            print("Water spell")
        else:
            print("Unknown spell type")

        if self.purpose == 1:
            print("Attack spell")
        elif self.purpose == 2:
            print("Defense spell")
        elif self.purpose == 3:
            print("Support spell")
        else:
            print("Unknown purpose")

SpellInterpreter().read_spell("v1020-23-1")