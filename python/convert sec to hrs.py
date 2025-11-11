sec = int(input("enter sec:"))
hours = sec // 3600
min =(sec%3600)//60
sec = sec % 60
print(f"{hours} Hours {min} min {sec} Seconds")
