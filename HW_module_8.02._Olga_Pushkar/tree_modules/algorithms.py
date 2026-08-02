from typing import Optional
from .avl_tree import AVLNode

def calculate_tree_sum(root: Optional[AVLNode]) -> int:
    """
    Рекурсивна функція для обчислення суми всіх ключів у AVL-дереві.
    Асимптотична складність: O(n), де n - кількість вузлів у дереві.
    """
    if root is None:
        return 0
    
    return root.key + calculate_tree_sum(root.left) + calculate_tree_sum(root.right)
