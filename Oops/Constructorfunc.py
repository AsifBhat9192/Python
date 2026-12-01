#Constructor or Dunder Function(double hyphen [--])
class RollsRoyce:
    def __init__(self,colour,interior):
        self.color=colour
        self.interior=interior
    def displaycolor(self):
        print(f'the color of car is {self.color}')
    def displayinterior(self):
            print(f'the interior is {self.interior}')
RollsRoyce_Phantom=RollsRoyce('Morning Haze','Leatheratte')
print('RR Phantom')
RollsRoyce_Phantom.displaycolor()
RollsRoyce_Phantom.displayinterior()            

#Task Make a program to make a phone
class Samsung:
     def __init__(self,processor,ram,rom,colour,):
          self.processor=processor
          