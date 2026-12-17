class DescribeMixin:
    def describe(self):
        class_name = type(self).__name__
        attrs = ", ".join(f"{k}={v!r}" for k, v in vars(self).items())
        return f"{class_name}({attrs})"


class Person(DescribeMixin):
    def __init__(self, name):
        self.name = name


class Point(DescribeMixin):
    def __init__(self, x, y):
        self.x = x
        self.y = y


class Student(Person):
    def __init__(self, name, marks):
        super().__init__(name)
        self.marks = marks


print(Point(2, 3).describe())
print(Student("Asha", 91).describe())
