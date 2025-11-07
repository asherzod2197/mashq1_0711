class Vehicle:
    def start(self):
        print("Transport vositasi ishga tushdi.")

    def stop(self):
        print("Transport vositasi to‘xtadi.")

class Car(Vehicle):
    def start(self):
        super().start() 
        print("Mashina dvigateli ishga tushdi.")

    def stop(self):
        super().stop() 
        print("Mashina to‘xtab, motor o‘chirildi.")


car1 = Car()
car1.start()
car1.stop()
