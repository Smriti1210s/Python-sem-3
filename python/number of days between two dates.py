from datetime import date

y1, m1, d1 = map(int, input("Enter first date (YYYY MM DD): ").split())
y2, m2, d2 = map(int, input("Enter second date (YYYY MM DD): ").split())

date1 = date(y1, m1, d1)
date2 = date(y2, m2, d2)

days = abs((date2 - date1).days)
print("Number of days between:", days)
