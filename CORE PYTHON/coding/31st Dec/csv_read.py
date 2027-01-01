import csv

with open("CORE PYTHON\\coding\\31st Dec\\data.csv",'r') as f:
    r=csv.reader(f)
    for i in r:
        print(i)