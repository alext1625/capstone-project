
def hcf(numbers):
    for num in numbers:
        if type(num) != int:
            return "List must contain only integers."
    numbers.sort()
    num = numbers[0]
    while num > 1:
        if all(number % num == 0 for number in numbers):
            return num
        else:
            num -= 1
    return 1


def lcm(numbers):
    for num in numbers:
        if type(num) != int:
            return "List must contain only integers."
    numbers.sort()
    num = numbers[-1]
    while True:
        if all(num % number == 0 for number in numbers):
            return num
        else:
            num += numbers[-1]


print("\nHi! Welcome to the Highest Common Factor and Lowest Common Multiple calculator!\n")

while True:
    mode_input = input(
        "Would you like to calculate Highest Common Factor or Lowest Common Multiple? (hcf/lcm) or enter 'q' to Quit:")
    if mode_input.lower() == "hcf":
        print("Please enter numbers to find HCF, and enter '0' when ready to calculate")
        numbers = []
        while True:
            print(f"Numbers: {numbers}")
            num = int(input("Enter Number:"))
            if num == 0:
                if len(numbers) == 0:
                    print("No numbers entered, please enter numbers before calculating")
                else:
                    break
            else:
                numbers.append(num)
        result = hcf(numbers)
        print(f"Highest Common Factor: {result}")

    elif mode_input.lower() == "lcm":
        print("Please enter numbers to find LCM, and enter '0' when ready to calculate")
        numbers = []
        while True:
            print(f"Numbers: {numbers}")
            num = int(input("Enter Number:"))
            if num == 0:
                if len(numbers) == 0:
                    print("No numbers entered, please enter numbers before calculating")
                else:
                    break
            else:
                numbers.append(num)
        result = lcm(numbers)
        print(f"Lowest Common Multiple: {result}")

    elif mode_input.lower() == "q":
        break
    else:
        print("Error, invalid input. Please enter either")
