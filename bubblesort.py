A = [1,6,5,4,3,2,7]

def bubblesort(A):
    for i in range(len(A)):
        for j in range(len(A)):
            if A[i] < A[j]:
                A[i], A[j] = A[j], A[i]
    return A

def insertsort(A):
    for i in range(1,len(A)):
        x = A[i]
        j = i-1

        while j >=0 and x<A[j]:
            A[j+1] = A[j]
            j -= 1

        A[j+1] = x

    return A

print(insertsort(A))