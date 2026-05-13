try:
    number = int(input("Enter a decimal integer: "))
except ValueError:
    print("Please enter a valid whole number.")
else:
    if number == 0:
        print("Binary representation: 0")
    else:
        binary = ""
        negative = number < 0
        if negative:
            number = -number
        while number > 0:
            binary = str(number % 2) + binary
            number //= 2
        if negative:
            binary = "-" + binary
        print("Binary representation:", binary)
