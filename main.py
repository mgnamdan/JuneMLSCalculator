from calc import Calculator

def main():
    calculator = Calculator()

    print("")
    print("Enter an equation: ")
    equation = input(" --> ")

    print(calculator.evaluate(equation))


main()