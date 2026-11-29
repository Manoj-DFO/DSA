class MyStack(object):

    def __init__(self):
        self.val = []

    def push(self, x):
        self.val.append(x)

        for i in range(len(self.val) - 1):
            self.val.append(self.val.pop(0))

    def pop(self):
        return self.val.pop(0)
        
    def top(self):
        return self.val[0]

    def empty(self):
        return len(self.val) == 0