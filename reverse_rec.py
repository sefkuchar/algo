#recursive list using recursion

n = [1,2,5,4,2]

def reverse_list(lst):
    if len(lst) < 2:
        return lst    
    return lst[-1] + reverse_list(lst[:-1])

#for loop using recursion
def  loop_rec(f, v, col):
    if len(col) == 0:
        return v
    return loop_rec(f, f(v,col[0]), col[1])