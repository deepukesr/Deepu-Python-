
def circle_info(radius):
    area = 3.14 * radius ** 2
    
    circumference = 2 * 3.14 * radius
    return (area, circumference)  # Return as a tuple

r = float(input("Enter radius: "))
area, circ = circle_info(r)
print("Area:", area)
print("Circumference:", circ)
