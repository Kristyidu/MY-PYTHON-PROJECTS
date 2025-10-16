class Student:
    scores = []
    def __init__(self, id, name):
        self.id = id
        self.name = name

s1 = Student(1, "James")
s1.scores.append(90)
print("="*40)
print(s1.scores)

print("#"*40)
s2 = Student(2, "Mary")
print(s1.name)
print(s2.scores)

# from dataclasses import dataclass
