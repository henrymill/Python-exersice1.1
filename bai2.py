import math

radius_str = input("Enter the radius of the circle: ")
radius = float(radius_str) # Chuyển đổi chuỗi nhập vào thành số thực

circumference = 2 * math.pi * radius

print(f"The circumference of the circle is: {circumference}")