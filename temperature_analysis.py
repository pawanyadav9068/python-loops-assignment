#Name = PAWAN KUMAR YADAV
# Assignment: Python Loops & Automation - Subjective Question

#Task 1: Find Maximum and Minimum
temperatures = [28, 32, 35, 29, 31, 27, 30]

Highest = temperatures[0]
Lowest = temperatures[0]

for temp in temperatures:
    if temp > Highest:
        Highest = temp
    if temp < Lowest:
        Lowest = temp

print("Highest Temperature:", Highest)
print("Lowest Temperature:", Lowest)

#Task 2: Count Hot Days
temperatures = [28, 32, 35, 29, 31, 27, 30]

hot_days = 0

for temp in temperatures:
    if temp <= 30:
        continue   
    hot_days += 1

print("Hot Days (>30°C):", hot_days)

#Task 3: Alert System
temperatures = [28, 32, 35, 40, 31, 33, 30]

hot_days = 0
day = 0

for temp in temperatures:
    day += 1
    
    if temp >= 40:
        print("Hot Days before alert:", hot_days)
        print(f"Alert! Extreme temperature {temp}°C detected on Day {day}")
        break
    
    if temp > 30:
        hot_days += 1