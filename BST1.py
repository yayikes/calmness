
class Node:
    def __init__(self, value):
        self.value = value
        self.left = self.right = None

class BST:
    def __init__(self):
        self.root = None

    def insert(self, root, value):
        if root is None:
            return Node(value)
        if value < root.value:
            root.left = self.insert(root.left, value)
        else:
            root.right = self.insert(root.right, value)
        return root

    def search(self, root, value):
        if root is None or root.value == value:
            return root
        if value < root.value:
            return self.search(root.left, value)
        return self.search(root.right, value)

    def delete(self, root, value):
        if root is None:
            return root
        if value < root.value:
            root.left = self.delete(root.left, value)
        elif value > root.value:
            root.right = self.delete(root.right, value)
        else:
            if root.left is None:  return root.right
            if root.right is None: return root.left

            temp = self.minNode(root.right)
            root.value = temp.value
            root.right = self.delete(root.right, temp.value)
        return root

    def minNode(self, node):
        while node.left:
            node = node.left
        return node

    def inorder(self, root):
        if root:
            self.inorder(root.left)
            print(root.value, end=" ")
            self.inorder(root.right)

    # ----------------------------------
    # NEW: Preorder traversal
    # ----------------------------------
    def preorder(self, root):
        if root:
            print(root.value, end=" ")
            self.preorder(root.left)
            self.preorder(root.right)

    # ----------------------------------
    # NEW: Postorder traversal
    # ----------------------------------
    def postorder(self, root):
        if root:
            self.postorder(root.left)
            self.postorder(root.right)
            print(root.value, end=" ")


# ------------------
# Menu-driven main
# ------------------
bst = BST()

while True:
    print("\n1.Insert  2.Delete  3.Search  4.Inorder  5.Preorder  6.Postorder  7.Exit")
    ch = int(input("Choice: "))

    if ch == 1:
        x = int(input("Value: "))
        bst.root = bst.insert(bst.root, x)


    elif ch == 2:
        x = int(input("Value: "))
        if bst.search(bst.root, x):
            bst.root = bst.delete(bst.root, x)
            print("Deleted:", x)
        else:
            print("Value not found!")


    elif ch == 3:
        x = int(input("Value: "))
        print("Found" if bst.search(bst.root, x) else "Not Found")

    elif ch == 4:
        bst.inorder(bst.root)
        print()

    elif ch == 5:
        bst.preorder(bst.root)
        print()

    elif ch == 6:
        bst.postorder(bst.root)
        print()

    else:
        break