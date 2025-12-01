class Node:
    def __init__(self, val, left = None, right = None):
        self.val = val
        self.left = left
        self.right = right

class TreeSet():
    def __init__(self):
        self.root = None
        self.countx = 0

    def contains(self, x):
        n = self.root
        while n != None:
            if x == n.val:
                return True
            if x < n.val:
                n = n.left
            else:
                n = n.right
        return False   
    
    def add(self, x):
        if not self.contains(x):
            n = self.root
            if n == None:
                self.root = Node(x)
            else:
                while True:
                    if x == n.val:
                        return
                    elif x < n.val:
                        if n.left == None:
                            n.left = Node(x)
                            break
                        else:
                            n = n.left
                    else:
                        if n.right == None:
                            n.right = Node(x)
                            break
                        else:
                            n = n.right
            self.countx += 1

    def min(self):
        n = self.root
        if n == None:
            return None
        while n.left != None:
            n = n.left
        return n.val
        
    def max(self):
        n = self.root
        if n == None:
            return None
        while n.right != None:
            n = n.right
        return n.val
        
    def remove(self, x):
        if self.contains(x):
            self.root = self._remove(self.root, x)
            self.countx -= 1

    def _remove(self, node, x):
        if node is None:
            return None
        if x < node.val:
            node.left = self._remove(node.left, x)
        elif x > node.val:
            node.right = self._remove(node.right, x)
        else:
            if node.left is None:
                return node.right
            elif node.right is None:
                return node.left
            else:
                temp = node.right
                while temp.left is not None:
                    temp = temp.left
                node.val = temp.val
                node.right = self._remove(node.right, temp.val)
        return node

    def size(self):
        return self.countx
    
    def count(self, lo, hi):
        return self._count(self.root, lo, hi)

    def _count(self, node, lo, hi):
        if node is None:
            return 0
        if node.val < lo:
            return self._count(node.right, lo, hi)
        elif node.val > hi:
            return self._count(node.left, lo, hi)
        else:
            return 1 + self._count(node.left, lo, hi) + self._count(node.right, lo, hi)
