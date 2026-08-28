
user_choice = int(input("Enter [1] to convert Celsius into Fahrenheit or [2] to convert Fahrenheit into Celsius: "))
print(user_choice)

if user_choice == 1:
    celsius_input = int(input("Enter Celsius to convert: "))
    celsius_output = (celsius_input * 1.8) + 32
    print(celsius_input, "Celsius equals to", celsius_output, "Fahrenheit")
    

if user_choice == 2:
    fahrenheit_input = int(input("Enter Fahrenheit to convert: "))
    fahrenheit_output = (fahrenheit_input -32) / 1.8
    print(fahrenheit_input, "Fahrenheit equals to", fahrenheit_output, "Celsius")



        
