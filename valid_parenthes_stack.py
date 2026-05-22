class stack:

    def __init__(self):

        self.stack = []
        self.stack_size = 100
        self.top = -1

    def push_stack(self, x):

        if self.top >= self.stack_size - 1:
            print("Stack Overflow")
            return

        self.top += 1
        self.stack.append(x)

    def pop_stack(self):

        if self.top == -1:
            print("Stack Underflow")
            return

        self.stack.pop()
        self.top -= 1

    def valid_parenthese(self, a):

        opening = ["[", "{", "("]
        closing = ["]", "}", ")"]

        b = 0

        for i in a:

            if i in opening:

                self.push_stack(i)

            elif i in closing:

                if self.stack == []:
                    print("Invalid")
                    return

                else:

                    if i == "]" and self.stack[-1] == "[":
                        self.pop_stack()

                    elif i == "}" and self.stack[-1] == "{":
                        self.pop_stack()

                    elif i == ")" and self.stack[-1] == "(":
                        self.pop_stack()

                    else:
                        print("Invalid")
                        return

            else:
                b = 1

        if b == 1:
            print("No parenthese Entered")

        elif self.stack == []:
            print("Valid")

        else:
            print("Invalid")


s1 = stack()

paren = list(input("Enter parenthese: "))

s1.valid_parenthese(paren)