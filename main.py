import csv


try:
    file = open("Hotel.csv", "r")  ##r = อ่านไฟล์  w = เขียนไฟล์ a = append
    data = csv.reader(file)

    for row in data:
      print(row)

    file.close()
except FileNotFoundError:
  print("ไม่พบไฟล์ Hotel.csv กรุณาตรวจสอบชื่อไฟล์อีกครั้ง")




## context manager
read_data = []

with open("Hotel.csv", "r") as file:
  data = csv.reader(file)
  for row in data:
    read_data.append(row)



## for loop to calculate avg. price per night
prices = []

for row in read_data[1:]:
  prices.append(int(row[4]))

print(f"AVG price per night: {sum(prices)/len(prices)}")