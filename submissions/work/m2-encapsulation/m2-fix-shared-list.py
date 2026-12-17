class Team:

  def __init__(self, name):
    self.name = name
    self.members = []  # Each Team instance gets its own separate list

  def add(self, person):
    self.members.append(person)


red = Team("Red")
blue = Team("Blue")
red.add("Asha")
blue.add("Ravi")
print(red.members)  # ['Asha']
print(blue.members)  # ['Ravi']
