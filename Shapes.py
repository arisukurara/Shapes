from classes import *

def main():
    shapes = [
        Rectangle(62, 25, "Rectangle_1"),
        Rectangle(45, 325, "Rectangle_2"),
        Circle(0, 0, 5, "Circle_1"),
        Circle(2, 2, 10, "Circle_2"),
        Square(56.43, "Square")
    ]

    print("--- Polymorphism check ---")
    for shape in shapes:
        print(f"{shape.name} Area = {shape.area:.2f}")
    print()


    print('--- Getter/setter check ---')
    c = shapes[2]
    print(f"{c.name} Current:  {c.area:.2f}")
    c.radius = c.radius * 2
    print(f"{c.name} Doubled: {c.area:.2f}")
    print()

    r = shapes[0]
    print(f"{r.name} Current:  {r.area:.2f}")
    r.length = r.length * 2
    r.width = r.width * 2
    print(f"{r.name} Doubled: {r.area:.2f}")
    print()

    s = shapes[4]
    print(f"{s.name} Current:  {s.area:.2f}")
    s.side = s.side * 2
    print(f"{s.name} Doubled: {s.area:.2f}")


if __name__ == "__main__":
    main()
