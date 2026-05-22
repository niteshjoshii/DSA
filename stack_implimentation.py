#stack implimentation
#push 2 3 4 5
#pop 
#5
#4
#3
#2
#it work on top variable
class stack:
    def __init__(self):
        self.stack=[]
        self.stack_size=10
        self.top=-1
    def push_stack(self,x):
        if self.top >= self.stack_size -1:
            print("Stack Overflow")
            return
        else:
            self.top+=1
            self.stack.append(x)
            print("Push successfull")
            return
    def pop_stack(self):
        if self.top==-1 or self.stack == []:
            print("Stack Underflow")
            return
        else:
            self.stack.pop()
            self.top-=1
            print("Pop Syccessfull")
            return
    def display_stack(self):
        return (self.stack)
s1=stack()
s1.push_stack(10)
s1.push_stack(20)
s1.push_stack(30)
s1.push_stack(40)
s1.push_stack(50)
s1.push_stack(60)
s1.pop_stack()
print(s1.display_stack())





