class Student:
    def __init__(self, firstname, lastname):
        self.firstname = firstname
        self.lastname = lastname
        self.score = []

    def fullname(self):
        return f"{self.firstname} {self.lastname}"

    def add_score(self, new_score): 
        self.score.append(new_score)

    def total_score(self):
        return sum(self.score)

    def lowest_score(self):
        if not self.score:  
            return 0  
        return min(self.score)

    def highest_score(self):
        if not self.score:
            return 0
        return max(self.score)     

joseph = Student("Joseph", "Abu")
sani = Student("Sani", "Ibrahim")

print(sani.firstname)
print()
print(sani.score)
print()
sani.add_score(1)
sani.add_score(19)
sani.add_score(4)
print()
print(f"{sani.firstname} {sani.lastname}'s scores are: {sani.score}")
print()        
print(f"Your total score is: {sani.total_score()}") 
print(f"Your lowest score is: {sani.lowest_score()}") 
print(f"Your highest score is: {sani.highest_score()}")

print(joseph.firstname)
print()
print(joseph.score)
print()
joseph.add_score(10)
joseph.add_score(9)
joseph.add_score(20)
print()
print(f"{joseph.firstname} {joseph.lastname}'s scores are: {joseph.score}")
print()        
print(f"Your total score is: {joseph.total_score()}") 
print(f"Your lowest score is: {joseph.lowest_score()}") 
print(f"Your highest score is: {joseph.highest_score()}")





 
