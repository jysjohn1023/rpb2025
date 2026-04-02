def main():
    print("Let's implement division. Type two numbers for x and y")
    
    x = int(input("x > "))
    y = int(input("y > "))
    
    if divide(x,y)!=None:
        print("%d / %d = %0.3f" % (x, y, divide(x, y)))
    
def add(a, b):
    return a + b
    
def divide(x,y):
    if y==0:
        print("Error: cannot divide by zero.")
        return None
    else:
        return x/y
