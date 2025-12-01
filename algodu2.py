n = int(input())

first = list(map(int, input().split()))
second = list(map(int, input().split()))
A = first
B = second

def bin_search(A, x):
    d = 0
    h = len(A) - 1
    while d < h:
        mid = (h + d) // 2
        if x <= A[mid]:
            h = mid
        else:
            d = mid + 1
    return d

def bin_search_last(A, x):
    d = 0
    h = len(A) - 1
    while d < h:
        mid = (h + d + 1) // 2
        if x < A[mid]:
            h = mid - 1
        else:
            d = mid
    return d

def occurrences(A, x):
    first = bin_search(A, x)
    last = bin_search_last(A, x)
    if first <= last and A[first] == x and A[last] == x:
        return last - first + 1
    else:
        return 0

for i in B:
    print(occurrences(A, i))
