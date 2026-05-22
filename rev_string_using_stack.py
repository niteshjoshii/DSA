class stack:
    def __init__(self):
        self.stack=[]
        self.stack_size=100
        self.top=-1
    def push_stack(self,x):
        if self.top >= self.stack_size -1:
            print("Stack Overflow")
            return
        else:
            self.top+=1
            self.stack.append(x)
            return
    def pop_stack(self):
        if self.top==-1 or self.stack == []:
            print("Stack Underflow")
            return
        else:
            print(self.stack[self.top],end="")
            self.stack.pop()
            self.top-=1
            return
    def display_stack(self):
        return (self.stack)
    def reverse_string(self,m):
        for i in m:
            self.push_stack(i)
        for j in range(self.top+1):
            self.pop_stack()
s1=stack()
string=str(input("Enter String you Want to reverse "))
s1.reverse_string(string)
