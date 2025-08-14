class bus:
    def __init__(self,fare):
        self.fare=fare
    def display(self):
        print("your fare is ",self.fare)
class car(bus):
    def __init__(self,color,fare):
        self.color=color
        super().__init__(fare)
    def screen(self):
        print("your color is",self.color)
        
ob=car("white",900)
ob.display()
ob.screen()