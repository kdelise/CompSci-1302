'''Task 1'''
class Node:
    def __init__(self, value=0, next = None):
        self.value = value
        self.next = next

def game(n, k):
    ''' Starts a circular list from numbers 0 to n-1 '''
    head = Node(0)
    current = head
    for i in range(1, n):
        current.next = Node(i)
        current = current.next
        

    ''' Completes the circular link by making the last node point to the head '''
    current.next = head

    ''' Begins an elimination process where it eliminates the next node until
    there is only one node left '''
    current = head

    '''Loops until there is only one node remaining'''
    while current.next != current:
        skip = (k-1)%n
        for _ in range(skip):
            current = current.next
        current.next = current.next.next
        n-=1

    ''' Returns the last node value remaining as the 'winner' '''
    return current.value


print()
n = 11
k = 8
result = game(n, k)
print('Task 1')
print(result)
print()
'''I know the output is wrong but 
I cant find the issue with my code... sorry (｡•́︿•̀｡)'''


'''Task 2'''
class TreeNode:
  def __init__(self, value, left=None, right=None):
    self.value = value
    self.left = left
    self.right = right
def tree_info(node):

  '''Height looks within the node and if it is not None,
  it takes the max of edges from the root node to the leaf node on each side 
  and adds them to the constant 1'''
  def height(node):
    if not node:
            return 0
    return 1 + max(height(node.left), height(node.right))
  
  '''Leaf starts at the grandparent node and if there are parent nodes
  returns 1 and then adds all the nodes that dont have child nodes together'''
  def leaf(node):
    if node is None:
      return 0
    if node.left is None and node.right is None:
      return 1
    return leaf(node.left) + leaf(node.right)
  
  '''Full starts from the grandparent node and works it way down to the
  leaf node(s). If the leaf node(s) have either 0 or 2 child nodes it comes
  back full if not it comes back not full'''
  def full(node):
    if node is None:
      return True
    if (node.left is None and node.right is not None) or (node.left is not None and node.right is None):
            return False
    return full(node.left) and full(node.right)
  
  '''Balance starts from the grandparent node down to the leaf node.
  A balanced tree is when the left and right subtree have at most 1 difference
  between each other'''
  def balance(node):
     if node is None:
        return True
     l_height = height(node.left)
     r_height = height(node.right)
     if abs(l_height - r_height) > 1:
        return False
     return balance(node.left) and balance(node.right)
  
  tree_height = height(node)
  tree_leaf = leaf(node)
  tree_full = full(node)
  tree_balanced = balance(node)

  '''subtracting 1 gives it a zero base to start from'''
  print("Height of the tree:", tree_height-1)
  print("Number of leaf nodes:", tree_leaf)
  print("Is full:", tree_full)
  print("Is balanced:", tree_balanced)
  print()

node = TreeNode(3, TreeNode(9, TreeNode(4), TreeNode(5)), TreeNode(8))

print('Task 2')
tree_info(node)