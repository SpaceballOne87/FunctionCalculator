import math
import numpy as np
import sympy as sy
from sympy import symbols, diff, lambdify
import matplotlib.pyplot as plt
from scipy.integrate import odeint
from numpy import log, sin, cos, tan
from mpl_toolkits.mplot3d import Axes3D

print("Select operation: ")
print("1. Law of Sines")
print("2. Law of Cosines")
print("3. Right Triangle Angle Finder")
print("4. Logarithms")
print("5. Derivatives")
print("6. Integrals")
print("7. Factorials")
print("8. Ellipse")
print("9. Square")
print("10. Triangle")
print("11. Circle")
print("12. Cube")
print("13. Pyramid")
print("14. Sphere")
print("15. Torus")
print("16. Cylinder")
print("17. Cone")
print("18. Frustrum")
print("19. 2x2 Determinant Matrix")
print("20. 3x3 Determinant Matrix")
print("21. Differential Equations")
print("22. 3D Function Graphing")
print("23. Physics Kinematics Displacement: Only Initial Velocity Is Known")
print("24. Physics Kinematics Displacement: Initial and Final Velocity Are Known")
print("25. Physics Kinematics Final Velocity")

while True:
    choice = input("Enter choice (1/2/3/4/5/6/7/8/9/10/11/12/13/14/15/16/17/18/19/20/21/22/23/24/25):")

    if choice in ('1', '2', '3', '4', '5', '6', '7', '8', '9', '10',
                  '11', '12', '13', '14', '15', '16', '17', '18', '19', '20', '21', '22', '23', '24', '25'):

        try:
            if choice == '1': #Law of Sines
                x = float(input("Known Angle Degrees: "))
                y = float(input("Length of Side Opposite Known: "))
                z = float(input("Length of Side Opposite Unknown: "))

                a = (math.sin(math.radians(x)) / y) * z
                b = math.degrees(math.asin(a))
                print(round(b, 2))

            elif choice == '2': #Law of Cosines
                a = float(input("Enter 1st side: "))
                b = float(input("Enter 2nd side: "))
                c = float(input("Enter 3rd side: "))

                def angle(a, b, c):
                    return math.degrees(math.acos((c ** 2 - b ** 2 - a ** 2) / (-2.0 * a * b)))

                angA = angle(a, b, c)
                angB = angle(b, c, a)
                angC = angle(c, a, b)

                assert angA + angB + angC == 180.0

                print(round(angA, 2))
                print(round(angB, 2))
                print(round(angC, 2))

            elif choice == '3': #Triangle Angle Finder Using Side Lengths
                opposite = float(input("Enter value for opposite side length: "))
                adjacent = float(input("Enter value for adjacent side length: "))
                hypotenuse = float(input("Enter value for hypotenuse side length: "))

                degree_angle_sin = math.degrees(math.asin(opposite / hypotenuse))
                degree_angle_adjacent = 90 - degree_angle_sin
                degree_angle_hypotenuse = 180 - (degree_angle_sin + degree_angle_adjacent)

                print("The angles are Sin (opp/hyp): ", round(degree_angle_sin, 2),
                      ", 90 - Sin: ", round(degree_angle_adjacent, 2), ", Right angle: ",
                      round(degree_angle_hypotenuse, 2))

            elif choice == '4': #Logarithm
                x = float(input("Enter value for x: "))
                base = float(input("enter value for base: "))
                result = math.log(x, base)
                print("The logarithm of ", x, "with base", base, "is", round(result, 2))

            elif choice == '5': #Derivatives
                x_1 = symbols('x')
                function = input("Enter function in terms of x: ")
                derivative = diff(function, x_1)
                f = lambdify(x_1, function)
                f_prime = lambdify(x_1, derivative)

                print("Derivative: ", derivative)

                x = np.linspace(0, 10, 1000)
                plt.plot(x, f(x))
                plt.plot(x, f_prime(x))
                plt.fill_between(x, f(x), f_prime(x), where=[(x > 0) and (x < 4) for x in x])
                plt.show()

            elif choice == '6': #Integrals
                def f(x):  # using x^2
                    return x ** 2

                def g(x):  # using sqrt(x)
                    return x ** (1/2)

                x = sy.Symbol("x")
                print(sy.integrate(f(x)-g(x), (x, 0, 2)))
                # plot the integration
                x = np.linspace(0, 10, 1000)
                plt.plot(x, f(x))
                plt.plot(x, g(x))
                plt.fill_between(x, f(x), g(x), where=[(x > 0) and (x < 4) for x in x])
                plt.show()

            elif choice == '7': #Factorial
                num = int(input("Enter factorial base number: "))
                factorial = 1
                for i in range(1, num + 1):
                    factorial *= i
                print("Factorial:", factorial)

            elif choice == '8': #Ellipse
                a = float(input("Enter semi major axis: "))
                b = float(input("Enter semi minor axis: "))

                Area_of_Ellipse = math.pi * a * b
                Perimeter = 2 * math.pi * math.sqrt(((a ** 2) + (b ** 2)) / 2)

                print("Area of ellipse: ", round(Area_of_Ellipse, 2))
                print("Perimeter of ellipse: ", round(Perimeter, 2))

            elif choice == '9': #Square
                side_length = float(input("Enter side length: "))

                Area_of_Square = side_length ** 2
                Perimeter = side_length * 4

                print("Area of square: ", round(Area_of_Square, 2))
                print("Perimeter of square: ", round(Perimeter, 2))

            elif choice == '10': #Triangle
                base = float(input("Enter base: "))
                height = float(input("Enter height: "))

                Area_of_Triangle = 0.5 * base * height

                print("Area of Triangle", round(Area_of_Triangle, 2))

            elif choice == '11': #Circle
                diameter = float(input("Enter diameter: "))
                radius = diameter * 0.5

                Circumference = 2 * math.pi * radius
                Area_of_Circle = math.pi * radius ** 2

                print("Circumference", round(Circumference, 2))
                print("Area of Circle", round(Area_of_Circle, 2))

            elif choice == '12': #Cube
                side_length = float(input("Enter side length: "))
                Volume_of_Cube = side_length ** 3

                print("Volume of cube: ", round(Volume_of_Cube, 2))

            elif choice == '13': #Pyramid
                base = float(input("Enter base: "))
                height = float(input("Enter height: "))

                Volume_of_Pyramid = (1 / 3) * base * height

                print("Volume of pyramid: ", round(Volume_of_Pyramid, 2))

            elif choice == '14': #Sphere
                diameter = float(input("Enter diameter: "))
                radius = diameter * 0.5

                Volume_of_Sphere = (4 / 3) * math.pi * radius ** 3

                print("Volume of sphere: ", round(Volume_of_Sphere, 2))

            elif choice == '15': #Torus (Donut)
                R = float(input("Enter radius length for inner circle: "))
                r = float(input("Enter radius length for outer circle: "))

                Volume_of_Torus = 2 * (math.pi ** 2) * R * r ** 2
                Surface_Area = 4 * (math.pi ** 2) * R * r

                print("Volume of torus: ", round(Volume_of_Torus, 2))
                print("Surface area of torus: ", round(Surface_Area, 2))

            elif choice == '16': #Cylinder
                r = float(input("Enter radius length for ends: "))
                h = float(input("Enter height length: "))

                Area = math.pi * r ** 2
                Surface_Area = ((2 * (math.pi * r ** 2)) + (2 * math.pi * r * h))
                Volume_of_Cylinder = Area * h

                print("Volume of cylinder: ", round(Volume_of_Cylinder, 2))
                print("Surface area of cylinder: ", round(Surface_Area, 2))

            elif choice == '17': #Cone
                r = float(input("Enter radius length for base: "))
                h = float(input("Enter height length: "))

                Volume_of_Cone = (1 / 3) * math.pi * (r ** 2) * h

                print("Volume of cone: ", round(Volume_of_Cone, 2))

            elif choice == '18': #Frustrum (Cylinder with 2 different diameters)
                R = float(input("Enter radius length for bigger end: "))
                r = float(input("Enter radius length for smaller end: "))
                h = float(input("Enter height length: "))

                Surface_Area = ((math.pi * (R * r) * (math.sqrt((R - r) ** 2) + h ** 2))
                                + (math.pi * R ** 2) + (math.pi * r ** 2))
                Volume_of_Frustrum = ((1 / 3) * math.pi * h *
                                      ((R ** 2) + (R * r) + (r ** 2)))

                print("Volume of frustrum: ", round(Volume_of_Frustrum, 2))
                print("Surface area of frustrum: ", round(Surface_Area, 2))

            elif choice == '19': #2x2 Determinant Matrix
                num_1 = float(input("Enter first matrix number: "))
                num_2 = float(input("Enter second matrix number: "))
                num_3 = float(input("Enter third matrix number: "))
                num_4 = float(input("Enter fourth matrix number: "))
                num_5 = float(input("Enter fifth matrix number: "))
                num_6 = float(input("Enter sixth matrix number: "))
                num_7 = float(input("Enter seventh matrix number: "))
                num_8 = float(input("Enter eighth matrix number: "))

                matrix_1 = [num_1, num_2], [num_3, num_4]
                matrix_2 = [num_5, num_6], [num_7, num_8]

                determinant_1 = (num_1 * num_5) + (num_2 * num_7)
                determinant_2 = (num_1 * num_6) + (num_2 * num_8)
                determinant_3 = (num_3 * num_5) + (num_4 * num_7)
                determinant_4 = (num_3 * num_6) + (num_4 * num_8)

                print("Determinant:", determinant_1, determinant_2)
                print("            ", determinant_3, determinant_4)

            elif choice == '20': #3x3 Determinant Matrix
                num_1 = float(input("Enter 1st matrix number: "))
                num_2 = float(input("Enter 2nd matrix number: "))
                num_3 = float(input("Enter 3rd matrix number: "))
                num_4 = float(input("Enter 4th matrix number: "))
                num_5 = float(input("Enter 5th matrix number: "))
                num_6 = float(input("Enter 6th matrix number: "))
                num_7 = float(input("Enter 7th matrix number: "))
                num_8 = float(input("Enter 8th matrix number: "))
                num_9 = float(input("Enter 9th matrix number: "))
                num_10 = float(input("Enter 10th matrix number: "))
                num_11 = float(input("Enter 11th matrix number: "))
                num_12 = float(input("Enter 12th matrix number: "))
                num_13 = float(input("Enter 13th matrix number: "))
                num_14 = float(input("Enter 14th matrix number: "))
                num_15 = float(input("Enter 15th matrix number: "))
                num_16 = float(input("Enter 16th matrix number: "))
                num_17 = float(input("Enter 17th matrix number: "))
                num_18 = float(input("Enter 18th matrix number: "))

                matrix_1 = [num_1, num_2, num_3], [num_4, num_5, num_6], [num_7, num_8, num_9]
                matrix_2 = [num_10, num_11, num_12], [num_13, num_14, num_15], [num_16, num_17, num_18]

                determinant_1 = (num_1 * num_10) + (num_2 * num_13) + (num_3 * num_16)
                determinant_2 = (num_1 * num_11) + (num_2 * num_14) + (num_3 * num_17)
                determinant_3 = (num_1 * num_12) + (num_2 * num_15) + (num_3 * num_18)

                determinant_4 = (num_4 * num_10) + (num_5 * num_13) + (num_6 * num_16)
                determinant_5 = (num_4 * num_11) + (num_5 * num_14) + (num_6 * num_17)
                determinant_6 = (num_4 * num_12) + (num_5 * num_15) + (num_6 * num_18)

                determinant_7 = (num_7 * num_10) + (num_8 * num_13) + (num_9 * num_16)
                determinant_8 = (num_7 * num_11) + (num_8 * num_14) + (num_9 * num_17)
                determinant_9 = (num_7 * num_12) + (num_8 * num_15) + (num_9 * num_18)

                print("Determinant:", determinant_1, determinant_2, determinant_3)
                print("            ", determinant_4, determinant_5, determinant_6)
                print("            ", determinant_7, determinant_8, determinant_9)

            elif choice == '21': #Differential Equations
                def model(y, t, k):
                    dydt = -k * y
                    return dydt

                y0 = 5  # Initial condition
                t = np.linspace(0, 10, 100)  # Time points
                k = 0.3  # Decay constant

                solution = odeint(model, y0, t, args=(k,))
                plt.figure(figsize=(10, 6))
                plt.plot(t, solution)
                plt.xlabel('Time')
                plt.ylabel('y(t)')
                plt.title('Exponential Decay: dy/dt = -0.3y')
                plt.grid(True)
                plt.show()

            elif choice == '22': #3D Function Graphing
                X = np.linspace(-5, 5, 100)
                Y = np.linspace(-5, 5, 100)
                X, Y = np.meshgrid(X, Y)
                Z = np.sin(np.sqrt(X ** 2 + Y ** 2))

                fig = plt.figure()
                ax = fig.add_subplot(111, projection='3d')
                ax.plot_surface(X, Y, Z, cmap='viridis')
                plt.show()

            elif choice == '23': #Kinematics Displacement: Only Initial Velocity Kniown
                velocity_initial = float(input("Enter initial velocity: "))
                time = float(input("Enter time: "))
                acceleration = float(input("Enter acceleration: "))

                displacement = (velocity_initial * time) + (0.5 * acceleration * time ** 2)

                print("Displacement: ", round(displacement, 2))

            elif choice == '24':  #Kinematics Displacement: Initial And Final Velocity Are Known
                velocity_initial = float(input("Enter initial velocity: "))
                velocity_final = float(input("Enter final velocity: "))
                time = float(input("Enter time: "))

                displacement = (0.5 * (velocity_initial + velocity_final)) * time

                print("Displacement: ", round(displacement, 2))

            elif choice == '25': #Kinematics Final Velocity
                velocity_initial = float(input("Enter initial velocity: "))
                acceleration = float(input("Enter acceleration: "))
                time = float(input("Enter time: "))

                velocity_final = velocity_initial + (acceleration * time)

                print("Final velocity: ", round(velocity_final, 2))


            next_calculation = input("Let's do next calculation? (yes/no): ")
            if next_calculation == "no":
                break


        except:
            print("Invalid input. Please enter a number.")
            continue

    else:
        print("Done")
        quit()
