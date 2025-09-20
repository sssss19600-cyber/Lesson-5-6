# try:
#     num_1 = int(input("Enter the first number: "))
#     num_2 =int(input("Enter the second number: "))
#     res=num_1/num_2
#     print(f"{num_1}/{num_2}={res}")
# except ZeroDivisionError:
#     print("U cannot division by zero, stupid")
# except ValueError:
#     print("Are u stupid or u just cant use a calculator properly? Bro, delete System32")
# finally:
#     print("Wow, u can doing it properly")

try:
    def cinema():
        print("New costumer")
        age=int(input("Enter your age: "))
        if (age>=18):
            print('Welcome!')
        else:
            raise ValueError
except ValueError as e:
    print("Can u open your eyes and see its 18 years old film")



cinema()