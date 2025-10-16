import calendar

year = int(input("Enter year: "))
month = int(input("Enter month (1-12): "))

print("The first day is:", calendar.day_name[calendar.monthrange(year, month)[0]])
