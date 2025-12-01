#k, vsetky 0,1 stringy dlzky k, take ze nemoze byt 11
    
def  loop_rec(f, v, col):
    if len(col) == 0:
        return v
    return loop_rec(f, f(v,col[0]), col[1])

def strings(k, s = ''):
    if k == 0:
        return [s]
    else:
        temp = strings(k-1, s + '0')
        if s == '' or s[-1] != '1':
            temp += strings(k-1, s + '1')
        return temp

def upscale(k, n,start = 1 ,temp = []):
    if k == 0:
        print(temp)
    else:
        for i in range(start, n+1):
            upscale(k-1, n, i+1, temp + [i])

upscale(3,5)
x = strings(4)
for s in x:
    print(s)