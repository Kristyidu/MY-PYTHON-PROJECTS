import random
from enum import Enum 

class SecurityForce(Enum):
    name = "name"
    rank = "rank"
    riffle = "riffle"

class SecurityPersonnel(Enum):
    name = "name"
    rank = "rank"
    riffle = "riffle"

class Security:

    def __init__(self, name, rank, riffle):
        self.name = name
        self.rank = rank
    
    police = ("police", "Civil-Defence")
    
print(Security)