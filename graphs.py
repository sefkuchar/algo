A = [[0,1,0,1],[1,0,1,0],[0,1,0,1],[1,0,1,0]]

def list_of_lists(A):
    B = []
    temp = []
    for i in range(len(A)):
        for j in range(len(A)):
            if A[i][j] != 0:
                temp.append(j)
        B.append(temp)
        temp = []
    return B

B = [[1, 3], [0, 2], [1, 3], [0, 2]]
C = [[1,2], [0,2], [0,1], []]
# def Matrix(B):
#     A = [[0]*len(B) for i in range(len(B))] 
#     for i in range(len(B)):
#         for j in range(len(B[i])):
#             A[i][B[i][j]] = 1
#     return A
            
# print(Matrix(B))  

def souvislost(B):
    visited = [False] * len(B)
    start = 0
    q = [start]

    while len(q) > 0:
        x = q.pop(0)
        if not visited[x]:
            visited[x] = True
            q.extend(B[x])
    
    return all(visited)

def souvislost2(B):
    visited = {node: False for node in B}
    start = list(B.keys())[0]
    q = [start]

    while len(q) > 0:
        x = q.pop(0)
        if not visited[x]:
            visited[x] = True
            q.extend(B[x])

    return all(visited.values())
#kolko komponent ma graf
def count_components(B):
    visited = [False] * len(B)
    count = 0

    for i in range(len(B)):
        if not visited[i]:
            q = [i]
            while len(q) > 0:
                x = q.pop(0)
                if not visited[x]:
                    visited[x] = True
                    q.extend(B[x])
            count += 1

    return count

# Example usage:
graph = [[1], [0, 2], [1], [4], [3]]
print(count_components(C))  # Output: 2

def create_graph(matrix):
    graph = {}
    for i in range(len(matrix)):
        for j in range(len(matrix[0])):
            if matrix[i][j] == 1:
                neighbors = []

                if i-1 >= 0 and matrix[i-1][j] == 1:
                    neighbors.append((i-1, j))

                if i+1 < len(matrix) and matrix[i+1][j] == 1:
                    neighbors.append((i+1, j))

                if j-1 >= 0 and matrix[i][j-1] == 1:
                    neighbors.append((i, j-1))

                if j+1 < len(matrix[0]) and matrix[i][j+1] == 1:
                    neighbors.append((i, j+1))

                graph[(i, j)] = neighbors

    return graph

x = [
    [0,0,0,0,0,0,0],
    [0,1,0,1,1,1,0],
    [0,1,1,1,0,1,0],
    [0,0,0,0,0,0,0]
]
temp = create_graph(x)

print(souvislost2(temp))
print(list_of_lists(A))

                