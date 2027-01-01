from threading import Thread
import time


class Task1(Thread):
    def run(self):
        n=['k','d','f']
        for i in n:
            print(i)
            time.sleep(2)


class Task2(Thread):
    def run(self):
        for i in range(1,10):
            print(i)
            time.sleep(2)


class Task3(Thread):
    def run(self):
        a=10
        b=23
        c=a+b
        print(c)
        time.sleep(2)

t1=Task1()
t2=Task2()
t3=Task3()

t1.start()
t2.start()
t3.start()