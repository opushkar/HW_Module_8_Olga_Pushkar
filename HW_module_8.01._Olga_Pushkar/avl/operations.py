from typing import Optional
from avl.tree import AVLNode

def find_min_value(root: Optional[AVLNode]) -> Optional[int]:
    """
    Знаходить найменше значення у двійковому дереві пошуку (або AVL-дереві).
    Оскільки ліве піддерево завжди містить менші значення, алгоритм
    ітеративно спускається по лівих гілках до самого кінця.
    """
    if root is None:
        return None
    
    current: AVLNode = root
    while current.left is not None:
        current = current.left
        
    return current.key
