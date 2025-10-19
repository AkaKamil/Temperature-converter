from time import sleep

def option1():
    print("1: Convert Celcius to Farenheit")
    
def option2():
    print("2: Convert Farenheit to Celcius")

def option3():
    print("3: Exit the application")

def celctofaren():
    print("Enter your amount below:")
    celc = float(input(""))
    farenfromcelc = (celc * (9/5))+32
    print(f"{celc}*C in farenheit is: {farenfromcelc}*F")
    
def farentocelc():
    print("Enter your amount below:")
    faren = float(input(""))
    celcfromfaren = (faren - 32) * (5/9)
    print(f"{faren}*F in celcius is:, {celcfromfaren:.2f}*C")



def welcome():
    print("Welcome to Kamil's temperature converter!")
    sleep(1)
    
    while True:
        print("\nWhat would you like to do today? Choose from one of the options below:")
        sleep(1)
        option1()
        option2()
        option3()

        choice = (input("Enter your choice here (1 or 2 or 3): "))
        if choice == "1":
            celctofaren()
        elif choice == "2":  
            farentocelc()
        elif choice == "3":
            print("Thank you for using my programme")
            break
        else:
            print("Invalid choice, enter 1 or 2 or 3.")

welcome()