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
            return
    def pop_stack(self):
        if self.top==-1 or self.stack == []:
            print("Stack Underflow")
            return
        else:
            temp=self.stack[self.top]
            self.stack.pop()
            self.top-=1
            return temp
    def display_stack(self):
        return (self.stack)
class queue_using_stack:
    def  __init__(self,s1,s2):
        self.s1=stack()
        self.s2=stack()
    def insert_in_queue(self,a):
        if self.s1.stack_size>10:
            print("queue Overflow")
            return
        else:
            self.s1.push_stack(a)
    def display_queue(self):
        return self.s1.display_stack()
    def delete_from_queue(self):
        while self.s1.top !=-1:
            temp =  self.s1.pop_stack()
            self.s2.push_stack(temp)
        deleted=self.s2.pop_stack()
        while self.s2.top != -1:
            temp1=self.s2.pop_stack()
            self.s1.push_stack(temp1)
        


q=queue_using_stack(s1=stack(),s2=stack())
q.insert_in_queue(10)
q.insert_in_queue(20)
q.insert_in_queue(30)
q.insert_in_queue(40)
q.insert_in_queue(50)
q.delete_from_queue()
print(q.display_queue())