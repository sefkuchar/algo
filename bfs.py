def minmoves(x,y):
    steps = [(2,1),(-2,1),(-2,-1),(2,-1),(1,2),(1,-2),(-1,2),(-1,-2)]
    visited = set()
    q = [(0,[0,0])]

    while q:
        moves, coords = q.pop(0)

        if coords[0] == x and coords[1] == y:
            return moves
        
        for i in steps:
            next = (coords[0] + i[0], coords[1] + i[1])

            q.append((moves+1, next))
            visited.add(next) 
    return -1

print(minmoves(5,5))