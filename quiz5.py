class Node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None

def print_tree(node, level=0):
    if node is not None:
        print_tree(node.right, level + 1)
        print("    " * level + str(node.data))
        print_tree(node.left, level + 1)

# membuat tree
root = Node(10)
root.left = Node(5)
root.right = Node(20)
root.left.left = Node(3)
root.left.right = Node(7)

# tampilkan tree
print_tree(root)