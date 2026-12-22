# Local Variable Declared Inside Function

def Fun():
    X = 10
    print(X)    
Fun()

# Global Variable Declared Outside Function

X = 100
def Fun():
    print(X)
Fun()    


