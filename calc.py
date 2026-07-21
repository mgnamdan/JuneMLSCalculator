class Calculator:

    def __init__(self):
        self.tokens = []
        self.equation = ""
        self.result = ""
        self.digits = ["0", "1", "2", "3", "4", "5", "6", "7", "8", "9", "."]
        self.operations = {"^": self.powerOf,
                           "*": self.multiply,
                           "/": self.divide,
                           "+": self.add,
                           "-": self.subtract}
        

    def powerOf(self, numOne, numTwo):
        return str(float(numOne) ** float(numTwo))
    

    def multiply(self, numOne, numTwo):
        return str(float(numOne) * float(numTwo))
    

    def divide(self, numOne, numTwo):
        try:
            return str(float(numOne) / float(numTwo))
        except ZeroDivisionError:
            return "Error"
        

    def add(self, numOne, numTwo):
        return str(float(numOne) + float(numTwo))
    

    def subtract(self, numOne, numTwo):
        return str(float(numOne) - float(numTwo))
    

    def tokenize(self, eqIn):
        num = self.result
        for char in eqIn:
            if char in self.operations.keys():
                self.tokens.append(num)
                self.tokens.append(char)
                num = ""
            elif char in self.digits:
                num += char
            else:
                continue
        self.tokens.append(num)


    def saveEq(self):
        self.equation = ""
        for idx in range(len(self.tokens)):
            if idx == len(self.tokens) - 1:
                self.equation += self.tokens[idx]
            else:
                self.equation += f"{self.tokens[idx]} "
        
    
    def evaluate(self, eqIn):
        self.tokenize(eqIn)
        self.saveEq()
        for operator in self.operations.keys():
            newTokens = [self.tokens[0]]
            for idx in range(1, len(self.tokens), 2):
                op = self.tokens[idx]
                right = self.tokens[idx+1]
                if op == operator:
                    left = newTokens.pop()
                    result = self.operations[op](left, right)
                    newTokens.append(result)
                else:
                    newTokens.append(op)
                    newTokens.append(right)
            self.tokens = newTokens
        self.result = self.tokens.pop()
        return f"{self.equation} = {self.result}"
    