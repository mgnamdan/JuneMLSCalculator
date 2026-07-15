# ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
# IMPORTS AND HELPER FUNCTIONS
# ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
def add(numOne, numTwo):
    return str(float(numOne) + float(numTwo))


def subtract(numOne, numTwo):
    return str(float(numOne) - float(numTwo))


def multiply(numOne, numTwo):
    return str(float(numOne) * float(numTwo))


def divide(numOne, numTwo):
    try:
        return str(float(numOne) / float(numTwo))
    except ZeroDivisionError:
        return "Error"


def powerOf(numOne, numTwo):
    return str(float(numOne) ** float(numTwo))
    


def verifyNum(number):
    if len(number) == 0:
        return False
    decimalUsed = False
    for x in range(len(number)):
        if number[x] in ["0", "1", "2", "3", "4", "5", "6", "7", "8", "9"]:
            continue
        elif number[x] == ".":
            if decimalUsed:
                return False
            else:
                decimalUsed = True
        else:
            return False
    return True

# ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
# MAIN FUNCTION DEFINITION
# ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
def main():
    # 1. Deciding to use the last result
    #   -> Check for result, prompt based on check
    # 2. Get the first number
    #   -> Don't use last result: get number
    #   -> Do use: set result
    # 3. Get the operation -> prompt
    # 4. Get the second number -> prompt
    # 5. Calculate and return result
    # 6. Prompt another calculation
    
    appOn = True
    result = ""

    operations = {"^": powerOf,
                  "*": multiply,
                  "/": divide,
                  "+": add,
                  "-": subtract}


    while appOn:
        # For any pass after the first, determine if user wants to use the last result or start fresh;
        # Loop keeps calculator locked in state until a valid input is given
        useLastResult = False
        if result != "" and result != "Error":
            validUseLast = False
            while not validUseLast:
                print("")
                print("Use last result? (y/n)")
                useLast = input(" --> ").lower()
                if useLast in ["y", "yes"]:
                    validUseLast = True
                    useLastResult = True
                elif useLast in ["n", "no"]:
                    validUseLast = True
                else:
                    print("Invalid choice - choose again")

        # If not continuing with last result, take input from user and verify a number (whole or decimal) was given
        if useLastResult == False:
            validFirstNum = False
            if not validFirstNum:
                print("")
                print("Enter a number: ")
                result = input(" --> ")
                if verifyNum(result):
                    validFirstNum = True
                else:
                    print("Invalid number - choose again!")

        # Set the first number to be used in operation as whatever is currently stored under 'result'
        firstNum = result

        # Take input from user to determine operation and verify valid input was given
        validOperation = False
        while not validOperation:
            print("")
            print("Enter an operation: (+, -, *, /)")
            operator = input(" --> ")

            if operator in operations.keys():
                validOperation = True
            else:
                print("Invalid operatior - try again!")

        # Take input from user to determine second number in operation and verify a number (whole or decimal) was given
        validSecondNum = False
        while not validSecondNum:
            print("")
            print("Enter another number:")
            otherNum = input(" --> ")
            if verifyNum(otherNum):
                validSecondNum = True
            else:
                print("Invalid number - choose again!")

        # Determine and print result
        result = operations[operator](result, otherNum)
        print(f"{firstNum} {operator} {otherNum} = {result}")

        # Determine if user wants to perform another operation
        validNextChoice = False
        while not validNextChoice:
            print("")
            print("Another operation? (y/n)")
            goAgain = input(" --> ").lower()
            if goAgain in ["y", "yes"]:
                validNextChoice = True
            elif goAgain in ["n", "no", "exit", "quit"]:
                validNextChoice = True
                appOn = False
            else:
                print("Invalid choice - choose again")


# ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
# MAIN FUNCTION CALL
# ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
main()