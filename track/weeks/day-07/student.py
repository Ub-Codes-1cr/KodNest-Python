class Student:
  def __init__(self,roll,name,age,marks):
    self.name = name
    self.age = age
    self.marks = marks
    self.roll = roll
    def study(self):
        print(f"{self.name} is studying")

  def setRoll(self, roll):
    self.roll = roll
  def getRoll(self):
    return self.roll
  def setName(self, name):
    self.name = name
  def getName(self):
    return self.name
  def setAge(self, age):
    self.age = age
  def getAge(self):
    return self.age
  def setMarks(self, marks):
    self.marks = marks
  def getMarks(self):
    return self.marks

s1 = Student(159,"Syed",22,86)
s2 = Student(160,"Ubada",21,85)
print(s1.name,s1.roll,s1.marks,s1.age)
print(s2.name,s2.roll,s2.marks,s2.age)
s1.setRoll(161)
print(s1.getRoll())
s1.setName("Syed Ubada")
print(s1.getName())

