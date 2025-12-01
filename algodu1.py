n = int(input())
num = []
cnt = []
cnt2 = []

def prime(n):
    global num
    i = 0
    while n != 1:
        i += 1
        if (n%i == 0) and (i != 1):
            num.append(i)
            n /= i
            i = 1
    return num

prime(n)

def count(num):
    global cnt, cnt2
    for i in range(len(num)):
        if num[i] not in cnt:
            cnt.append(num[i])
            cnt2.append(1)
        else:
            cnt2[cnt.index(num[i])] += 1

    return cnt, cnt2
        
count(num)

for i in range(len(cnt)):
    if i != (len(cnt)-1):
        if cnt2[i] == 1:
            print(cnt[i],' * ',end = '')
        else:
            print(cnt[i],'^', cnt2[i],' * ',end = '')
    else:
        if cnt2[i] == 1:
            print(cnt[i],end = '')
        else:
            print(cnt[i], '^', cnt2[i], end = '')