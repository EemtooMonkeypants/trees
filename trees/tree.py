# class Node:
#     def __init__(self, data):
#         self.data = data
#         self.left = None
#         self.right = None


# def inorder(node):
#     if node:
#         inorder(node.left)      # Visit left side
#         print(node.data)        # Visit root
#         inorder(node.right)    # Visit right side


# # Creating the tree
# root = Node("A")

# root.left = Node("B")
# root.right = Node("C")

# root.left.left = Node("D")
# root.left.right = Node("E")

# # Calling inorder traversal
# inorder(root)

class Node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None


def postorder(node):
    if node:
        postorder(node.left)     # Visit left side
        postorder(node.right)    # Visit right side
        print(node.data)         # Visit root


# Creating the tree
root = Node("A")

root.left = Node("B")
root.right = Node("C")

root.left.left = Node("D")
root.left.right = Node("E")

# Calling postorder traversal
postorder(root)
