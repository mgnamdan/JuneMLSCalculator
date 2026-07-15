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
    


def tokenize(operations, equation, lastResult=""):
    num = lastResult
    tokens = []
    for char in equation:
        if char in operations.keys():
            tokens.append(num)
            tokens.append(char)
            num = ""
        elif char in ["0", "1", "2", "3", "4", "5", "6", "7", "8", "9", "."]:
            num += char
        else:
            continue
    tokens.append(num)
    return tokens


def evaluate(operations, tokensIn):
    tokens = tokensIn
    for operator in operations.keys():
        newTokens = [tokens[0]]
        for idx in range(1, len(tokens), 2):
            op = tokens[idx]
            right = tokens[idx + 1]
            if op == operator:
                left = newTokens.pop()
                result = operations[op](left, right)
                newTokens.append(result)
            else:
                newTokens.append(op)
                newTokens.append(right)
        tokens = newTokens
    return tokens.pop()


def printEq(tokens):
    equation = ""
    for idx in range(len(tokens)):
        if idx == len(tokens) - 1:
            equation += tokens[idx]
        else:
            equation += f"{tokens[idx]} "
    return equation


def loadResult():
    try:
        with open("calcSave.txt", "r") as file:
            result = file.read()
    except FileNotFoundError:
        result = ""
    return result


def saveResult(result):
    with open("calcSave.txt", "w") as file:
        file.write(result)


# ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
# MAIN FUNCTION DEFINITION
# ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
def main():
    appOn = True

    operations = {"^": powerOf,
                  "*": multiply,
                  "/": divide,
                  "+": add,
                  "-": subtract}


    while appOn:
        result = loadResult()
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

        print("")
        print("Enter an equation:")
        eqIn = input(" --> ")

        if useLastResult:
            tokens = tokenize(operations, eqIn, result)
        else:
            tokens = tokenize(operations, eqIn)

        result = evaluate(operations, tokens)
        saveResult(result)
        
        print("")
        print(f"{printEq(tokens)} = {result}")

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