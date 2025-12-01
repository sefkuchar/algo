import math
pomoc = input()
n = math.ceil(len(pomoc)/2)
A = [n]
A = pomoc.split()

C = sorted(A)
x = input()

def issame(A,C):
    if A == C:
        return True
    else:
        return False
    
print(issame(A,C))

def bin_search(A, x):
    d = 0
    h = len(A)
    if x == A[(h+d)//2]:
        return (h+d)//2
    else:
        while x != A[(h+d)//2]:
            if x < A[(h+d)//2]:
                h = ((h+d)//2)-1
            else:
                d = ((h+d)//2)+1
        if x == A[(h+d)//2]:
            return (h+d)//2

if x not in A:
    print('-1')
else:   
    print('pos: ',bin_search(C,x))