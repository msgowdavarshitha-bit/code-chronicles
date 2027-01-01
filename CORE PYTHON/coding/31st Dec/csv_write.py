import csv
import csv_write

with open("CORE PYTHON\\coding\\31st Dec\\data.csv",'w',newline="") as f:
    a=csv.writer(f)
    a.writerow(['ID',"name",'age'])
    a.writerow([1,'Ji',22])
    f.close()
    print("Data stored successfully")


#using writerows()

with open("CORE PYTHON\\coding\\31st Dec\\data.csv",'w',newline="") as e:
    b=csv.writer(e)
    b.writerows([
        [10,"vara",22],
        [23,"ju",33],
        [11,"Mithun",145]
    ])
    e.close()
    print("Data stored")