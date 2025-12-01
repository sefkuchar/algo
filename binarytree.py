class Node:
    
    def __init__(self, data):
        self.data = data
        self.right = None
        self.left = None

class BinaryTree:

    def __init__(self, root = None):
        self.root = root

nums = [1,2,3,4,5,6,7]

def buildTree(nums):

    root = Node(nums[0])
    qu = [root]
    i = 1
    while i < len(nums):
        temp = qu.pop(0)
        if i < len(nums):
            temp.left = Node(nums[i])
            qu.append(temp.left)
            i += 1
        if i < len(nums):
            temp.right = Node(nums[i])
            qu.append(temp.right)
            i += 1
    return root

def display(node): 

    if not node: 
        return
    print(node.data)
    display(node.left)
    display(node.right)

def max_bst(root):
    temp = root
     
    while(temp.right):
        temp = temp.right
    return temp.data

def max(root):
    if root is None:
        return float('-inf')
    res = root.data
    left = max(root.left)
    right = max(root.right)
    if left > res:
        res = left
    if right > res:
        res = right
    return res

def reflect(root):
    if root is None:
        return None
    reflect(root.left)
    reflect(root.right)
    root.right, root.left = root.left, root.right


nums_tree = buildTree(nums)
print(max(nums_tree))
print(max_bst(nums_tree))
display(nums_tree)
reflect(nums_tree)
display(nums_tree)