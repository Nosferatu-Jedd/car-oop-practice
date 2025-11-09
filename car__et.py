class Car:
    def __init__(self, make, drive, transmission, color):#initialization or constructor
        self.make = make
        self.drive = drive
        self.transmission = transmission
        self.color = color

    def __str__(self):# to allow the object to be printed
        return f"make = {self.make.upper()}/ drive = {self.drive.upper()}/ transimission = {self.transmission.upper()}/ color = {self.color.upper()}"
    
    def rev(self):#method to make car rev
        print("Vroom")

cars = []

def car_brand_checker():#function to check if car brand is valid
    while True:
            
            valid_brands = ('honda', 'subaru', 'toyota', 'mercedez', 'chevrolet')
            brand = input("Enter car brand: ")
            if brand not in valid_brands:
                print("Please Enter a car brand")
            else:
                return brand

def car_drive_checker():#function to check if car drive is valid
    while True:
        valid_drives = ('AWD', '4WD', '2WD', 'RWD')
        drive = input("Enter car drive: ")

        if drive.lower() in ('all wheels drive', 'all wheel drive','allwheelsdrive', 'allwheeldrive', 'all', 'al;lwheel', 'allwheels', 'awd'):
            drive = 'AWD'
        
        elif drive.lower() in ('4 wheels drive', 'four wheels drive','4 wheel drive', 'four wheel drive','4wheelsdrive', 'fourwheelsdrive', '4 wheels', 'four wheels','4 wheel', 'four wheel', '4wheels', 'fourwheels', '4wheel', '4wheel'):
            drive = '4WD'

        elif drive.lower() in ('2 wheels drive', 'two wheels drive','2 wheel drive', 'two wheel drive','2wheelsdrive', 'twowheelsdrive', '2 wheels', 'two wheels','2 wheel', 'two wheel', '2wheels', 'twowheels', '2wheel', 'twowheel'):
            drive = '2WD'

        elif drive.lower() in ('rear wheels drive', 'rear wheel drive','rearwheelsdrive', 'rearwheeldrive', 'rear', 'rearwheel', 'rearwheels'):
            drive = 'RWD'

        if drive not in valid_drives:
            print("Please Enter a valid drive")
        else:
            return drive  
            

while True:
    question = input("Enter car? (Y or Yes)")

    if question.lower() in ('y','yes'):
    
        car_brand = car_brand_checker()#Function use
        car_drive = car_drive_checker()#Function use
        car_trans = input("Enter Car Transmission: ")
        car_color = input("Enter Car Color: ")

        #add car in cars list
        a = Car(car_brand, car_drive, car_trans, car_color)
        cars.append(a)
        print("Vehicle Added\n")
        a.rev() # calling method to make car rev

    else:
        #to print all cars
        for car in cars:
            print(car)
        print("Thank you!\n")
        print("Manual Cars")

        #to print all manual cars
        for car in cars:
            if car.transmission.lower() == "manual":
                print(car)

        break


    

    



