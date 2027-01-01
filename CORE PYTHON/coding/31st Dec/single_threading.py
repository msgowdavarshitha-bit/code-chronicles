import time

class Demo:
    def print_names(self):
        n=['ji','hi','hello']
        for i in n:
            print(i)
            time.sleep(4)

    def print_num(self):
        for i in range(0,10):
            print(i)
            time.sleep(4)

    def add(self):
        a=10
        b=22
        c=a+b
        print(c)
        time.sleep(5)

d1=Demo()
d1.print_names()
d1.print_num()
d1.add()