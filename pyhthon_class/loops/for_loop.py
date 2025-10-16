students_scores = {
    "Aisha": 95,
    "David": 82,
    "Mary": 99,
    "John": 78,
    "Sarah": 65,
    "Paul": 88,
    "Grace": 100,
    "James": 73,
    "Ruth": 84,
    "Daniel": 90,
    "Michael": 67,
    "Esther": 59,
    "Tunde": 48,
    "Ngozi": 34,
    "Chinedu": 27,
    "Hauwa": 72,
    "Ibrahim": 41,
    "Femi": 53,
    "Victoria": 68,
    "Samuel": 38
}
'''
A: 70 - 100
B: 60-69
c: 50-59
D: 40-49
E: 30-39
F: 0-29

a, b = (1, 2)
print(a, b) 
c = (1, 2)
d, f = c
print(d, f)

score = [1, 2, 10, 12]
for i in score:
    if i == 2:
       continue 
    print(i)


for student, score in students_scores.items():
    print(students_scores)

num = 0
num +1 
print('the munber is', {num})
'''
def greet(name):
    print(f'good afternoon', {name})
greet("Godiya")
greet ("TK")
greet ("Kristy")

def sum(a, b):
    c = a + b
    print("inside the fuction:", c)
    return c
result = sum (1,2)
print("outside function:", result)

'''
def incrementBy1 ():
    num += 1
    print(num)
incrementBy1 ()
'''





