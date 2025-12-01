def count_bracketings(n):
    if n == 0:
        return 1
    else:
        count = 0
        for i in range(n):
            count += count_bracketings(i) * count_bracketings(n-i-1)
        return count

n = int(input()) 
print(count_bracketings(n))
()()()
(())()
()(())
((()))