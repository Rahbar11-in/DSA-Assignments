class Node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None
def find_kth_smallest(root, k):
    numbers = []
    def store_values(current):
        if current is None:
            return
        store_values(current.left)
        numbers.append(current.data)
        store_values(current.right)
    store_values(root)
    if k <= 0 or k > len(numbers):
        return "Invalid k value"
    return numbers[k - 1]
root = Node(30)
root.left = Node(20)
root.right = Node(40)
root.left.left = Node(10)
root.left.right = Node(25)
root.right.left = Node(35)
root.right.right = Node(50)
k = 4
result = find_kth_smallest(root, k)
print("Kth smallest element is:", result)