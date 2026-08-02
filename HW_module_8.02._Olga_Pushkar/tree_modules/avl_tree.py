from typing import Optional

class AVLNode:
    def __init__(self, key: int) -> None:
        self.key: int = key
        self.height: int = 1
        self.left: Optional[AVLNode] = None
        self.right: Optional[AVLNode] = None

def get_height(node: Optional[AVLNode]) -> int:
    if not node:
        return 0
    return node.height

def get_balance(node: Optional[AVLNode]) -> int:
    if not node:
        return 0
    return get_height(node.left) - get_height(node.right)

def left_rotate(z: AVLNode) -> AVLNode:
    y: AVLNode = z.right  # type: ignore
    t2: Optional[AVLNode] = y.left

    y.left = z
    z.right = t2

    z.height = 1 + max(get_height(z.left), get_height(z.right))
    y.height = 1 + max(get_height(y.left), get_height(y.right))

    return y

def right_rotate(y: AVLNode) -> AVLNode:
    x: AVLNode = y.left  # type: ignore
    t3: Optional[AVLNode] = x.right

    x.right = y
    y.left = t3

    y.height = 1 + max(get_height(y.left), get_height(y.right))
    x.height = 1 + max(get_height(x.left), get_height(x.right))

    return x

def insert(root: Optional[AVLNode], key: int) -> AVLNode:
    if not root:
        return AVLNode(key)

    if key < root.key:
        root.left = insert(root.left, key)
    elif key > root.key:
        root.right = insert(root.right, key)
    else:
        return root

    root.height = 1 + max(get_height(root.left), get_height(root.right))

    balance: int = get_balance(root)

    if balance > 1:
        if root.left and key < root.left.key:
            return right_rotate(root)
        elif root.left:
            root.left = left_rotate(root.left)
            return right_rotate(root)

    if balance < -1:
        if root.right and key > root.right.key:
            return left_rotate(root)
        elif root.right:
            root.right = right_rotate(root.right)
            return left_rotate(root)

    return root
