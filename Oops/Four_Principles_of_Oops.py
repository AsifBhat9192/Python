#Principles  of Oops
#1- Encapsulation:

#Task (Mini Banking system)
class Banking:
    def __init__(self,mpin,name,account_number,balance,tpin):
        self._mpin=int(input(mpin))
        self.name=name
        self._accountnumber=int(account_number)
        self.__balance=int(balance)
        self.__tpin=int(input(tpin))
    def private(self):
        print('Balance Remaining= ',self.__balance)
        print('Enter Tpin= ',self.__tpin)


Customer1=Banking('Enter your pin: ','Asif Bhat','027770410000256589','150000','Enter your tpin: ')
Customer1.private()
 