class Employee:

  def __init__(self, name, salary):
    self.name = name
    self.salary = salary

  def describe(self):
    return f"{self.name} earns {self.salary}"


class Manager(Employee):

  def __init__(self, name, salary, team_size):
    super().__init__(name, salary)  # Initializes self.name and self.salary
    self.team_size = team_size

  def describe(self):
    return super().describe() + f" and leads {self.team_size}"


print(Manager("Meena", 90000, 5).describe())
# Prints: Meena earns 90000 and leads 5
