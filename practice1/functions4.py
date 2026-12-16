def circle(r):
    pi = 3.14
    area = pi * (r ** 2)
    circumference = 2 * pi * r
    return area, circumference
a, c = circle(5)

print("area", a, "circumference", c)
