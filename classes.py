from abc import ABC, abstractmethod
import math

class BasicShape(ABC):
    def __init__(self, area: float = 0.0, name: str = ''):
        self._area = area
        self._name = name

    @property
    def area(self):
        return self._area

    @area.setter
    def area(self, value:float):
        self._area = value

    @property
    def name(self):
        return self._name

    @name.setter
    def name(self, value:str):
        self._name = value

    @abstractmethod
    def calc_area(self):
        pass

class Circle(BasicShape):
    def __init__(self, x:float, y:float, r:float, n = 'Circle'):

        super().__init__(0.0, n)
        self._x_center = x
        self._y_center = y
        self._radius = r
        self.calc_area()
        self.name = n

    def calc_area(self):
        self._area = math.pi * (self._radius ** 2)
        return self._area

    @property
    def x_center(self):
        return self._x_center

    @property
    def y_center(self):
        return self._y_center
    
    @property
    def radius(self):
        return self._radius

    @radius.setter
    def radius(self, value: float):
        self._radius = value
        self.calc_area()

class Rectangle(BasicShape):
    def __init__(self, l:float, w:float, n = 'Rectangle'):

        super().__init__(0.0, n)
        self._length = l
        self._width = w
        self.name = n
        self.calc_area()

    def calc_area(self):
        self._area = self._length * self._width
        return self._area

    @property
    def length(self):
        return self._length

    @property
    def width(self):
        return self._width
    

    @length.setter
    def length(self, l:float):
        self._length = l
        self.calc_area()

    @width.setter
    def width(self, w:float):
        self._width = w
        self.calc_area()

class Square(Rectangle):

    def __init__(self, s:float, n: str = 'Square'):
        super().__init__(s, s, n)
        self.name = n
        self._side = s

    @property
    def side(self):
        return self._side

    @side.setter
    def side(self, value: float):
        self._side = value
        self._length = value
        self._width = value
        self.calc_area()