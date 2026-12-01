#Task '5 objects with features' "to build a house"
class Materials:
    def cement(self):
        print('56 bags of cement')
    def iron(self):
        print('10.5 quintal iron')
    def sand(self):
        print('15 Trucks of sand ')
    def bricks(self):
        print('25000 Bricks')
    def labours(self):
        print('total 21 labours needed')
House=Materials()
print('...Materials required to build the House...')
House.cement()
House.iron()                    
House.sand()
House.bricks()
House.labours()
