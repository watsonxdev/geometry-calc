import math
#geometry formulas
#Area
def triarea():
    print(round(0.5 * base * height,2))
def sqrarea():
    print(round(side**2,2))
def recarea():
    print(round(length * width,2))
def pararea():
    print(round(base * height,2))
def trparea():
    print(round(((base1 + base2)/2) *height,2))
def circarea():
    print(round(3.14* (radius ** 2),2))
#volume
def cubevol():
    print(round(side ** 3,2))
def recprismvol():
    print(round(length * width * height,2))
def cylindervol():
    print(round(3.14* (radius ** 2) * height,2))
def spherevol():
    print(round(4/3 * 3.14 * (radius ** 3),2))
def conevol():
    print(round(1/3 * 3.14 * (radius ** 3),2))
    
#surface area
def cubesurf():
    print(round(6 * side ** 2 ,2))
def cylinsurf():
    print(round((2 * 3.14 * radius * height) + (2 * 3.14 * (radius ** 2)),2))
def conesurf():
    print(round(3.14 * radius * length,2))
def spheresurf():
    print(round(4 * 3.14 * (radius**2),2))
    
#other
def distance():
    print(round(math.sqrt((x2 - x1) ** 2 + (y2-y1) **2),2))
def midpoint(x1, y1, x2, y2):
    mid_x = (x1 + x2) / 2
    mid_y = (y1 + y2) / 2
    print("Midpoint:", (round(mid_x, 2), round(mid_y, 2)))
def slope():
    print(round((y2-y1)/ (x2-x1),2))
def circumf():
    print(round(2 * 3.14 * radius,2))  
def pythero():
    print(round(math.sqrt(a**2 + b**2),2))
    
#Algebra 1
#linear equations
def slope_intercept(m, x, b):
    y = m * x + b
    print(round(y, 2))
def pointslope(x1, y1, m, x):
    b = y1 - m * x1
    slopeformeq = f"y = {m}x + {b}"
    print(slopeformeq)
#Quadratic
def standard_quad(a, b, c, x):
    y = a * (x ** 2) + b * x + c
    print(round(y, 2))
def vertex(a, h, k, x):
    y = a * (x - h) ** 2 + k
    print(round(y, 2))
def plusquad(a, b, c):
    discriminant = b ** 2 - 4 * a * c
    
    if discriminant < 0:
        print("The quadratic equation has no real roots.")
    else:
        x1 = (-b + math.sqrt(discriminant)) / (2 * a)
        x2 = (-b - math.sqrt(discriminant)) / (2 * a)
        print("Root 1:", round(x1, 2))
        print("Root 2:", round(x2, 2))
def avchange():
    print(round((y2-y1)/(x2-x1),2))

    
#list of commands accepted
formulalist = ("Area, Volume, Surface area, Distance, Midpoint, Slope, Circumference, Pythagoeran theroem, Slope intercept, Point Slope Form, Standard Quadratic, Vertex Quadratic, Quadratic formula, Average Change.")
print("Formulas Accepted")
print("------------------")
print(formulalist[0:97])
print(formulalist[97:191])
print(formulalist[191:200])
print("-----------------------------------------------")
#starting input to being while loop
start = input("Hello, would you like to start your calculator? ")
while start.lower() == "yes":
    #user inputs command
    hel = input("What do you need help with? ")
    #area
    if hel.lower() == "area":
        print("Shapes: Triangle, Square, Rectangle, Trapizoid, Parallelogram, Circle.")
        shape = input("What shape do you need to find the area of? ").lower()
        if shape == "triangle":
            base = int(input("Base: "))
            height = int(input("Height: "))
            triarea()
        elif shape == "square":
            side = int(input("Side length: "))
            sqrarea()
        elif shape == "rectangle":
            length = int(input("Length: "))
            width = int(input("Width: "))
            recarea()
        elif shape == "trapizoid":
            base1 = int(input("Top Line Length: "))
            base2 = int(input("Bottom Line Length: "))
            height = int(input("Height: "))
            trparea()
        elif shape == "circle":
            radius = int(input("Radius: "))
            circarea()
        elif shape == "parallelogram":
            base = int(input("Base: "))
            height = int(input("Height: "))
            pararea()
        else:
            print("Invalid")
            print("Try another shape or check your spelling")
    
    #volume
    elif hel.lower() == "volume":
        print("Shapes: Cube, Rectangular Prism, Cylinder, Cone, Sphere.")
        shape = input("What shape do you need to find the volume of? ").lower()
        if shape == "cube":
            side = int(input("Side length: "))
            cubevol()
        elif shape == "rectangle" or shape == "rectangular prism":
            length = int(input("Length: "))
            width = int(input("Width: "))
            height = int(input("Height: "))
            recprismvol()
        elif shape == "cylinder":
            radius = int(input("Radius: "))
            height = int(input("Height: "))
            cylindervol()
        elif shape == "sphere":
            radius = int(input("Radius: "))
            spherevol()
        else:
            print("Invalid")
            print("Try another shape or check your spelling")
    #suface area
    elif hel.lower() == "surface area":
        print("Shapes: Cube, Cylinder, Cone, Sphere.")
        shape = input("What shape do you need to find the suface area of? ").lower()
        if shape == "cube":
            side = int(input("Side: "))
            cubesurf()
        elif shape == "cone":
            radius = int(input("Radius: "))
            length = int(input("Length: "))
            conesurf()
        elif shape == "cylinder":
            radius = int(input("Radius: "))
            height= int(input("Height: "))
            cylinsurf()
        elif shape == "sphere":
            radius = int(input("Radius: "))
            spheresurf()
        else:
            print("Invalid")
            print("Please try again or check you spelling.")
    #distance
    elif hel.lower() == "distance":
        x1 = int(input("x1: "))
        x2 = int(input("x2: "))
        y1 = int(input("y1: "))
        y2 = int(input("y2: "))
        distance()
    #midpoint
    elif hel.lower() == "midpoint":
        x1 = int(input("x1: "))
        x2 = int(input("x2: "))
        y1 = int(input("y1: "))
        y2 = int(input("y2: "))
        midpoint(1,2,3,4)
    #slope
    elif hel.lower() == "slope":
        x1 = int(input("x1: "))
        x2 = int(input("x2: "))
        y1 = int(input("y1: "))
        y2 = int(input("y2: "))
        slope()
    #pythagorean theorem
    elif hel.lower() == "pythagorean theorem":
        a = int(input("a: "))
        b = int(input("b: "))
        pythero()
    #circumfrance
    elif hel.lower() == "circumference":
        radius = int(input("Radius: "))
        circumf()
    #liner
    elif hel.lower() == "slope intercept form":
        m = int(input("m: "))
        x = int(input("x: "))
        b = int(input("b: "))
        slope_intercept(m, x, b)
    elif hel.lower() == "point slope form":
        y = int(input("y: "))
        y1 = int(input("y1: "))
        m = int(input("m: "))
        x = int(input("x: "))
        x1 = int(input("x1: "))
        pointslope(x1, y1, m, x)
    elif hel.lower() == "standard quadratic":
        y = int(input("y: "))
        a = int(input("a: "))
        x = int(input("x: "))
        b = int(input("b: "))
        c = int(input("c: "))
        standard_quad(a, b, c, x)
    elif hel.lower() == "vertex quadratic":
        y = int(input("y: "))
        a = int(input("a: "))
        x = int(input("x: "))
        h = int(input("h: "))
        k = int(input("k: "))
        vertex(a, h, k, x)
    elif hel.lower() == "quadratic formula":
        a= int(input("a: "))
        b = int(input("b: "))
        c = int(input("c: "))
        plusquad(a, b, c)
    elif hel.lower() == "average change":
        y1 = int(input("y1: "))
        y2 = int(input("y2: "))
        x1 = int(input("x1: "))
        x2 = int(input("x2: "))
        avchange()
    elif hel.lower() == "quit":
        start = "no"
        print("Goodbye.")
        break
    else:
        print("Invalid command")
        print("Try a different command or check your spelling")