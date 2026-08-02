from typing import List, Optional
from avl import AVLNode, insert, find_min_value

def main() -> None:
    # Створення AVL-дерева
    root: Optional[AVLNode] = None
    keys: List[int] = [15, 10, 20, 8, 12, 25, 5]

    print(f"Вставлення елементів у дерево: {keys}")
    for key in keys:
        root = insert(root, key)

    # Виконання функції пошуку мінімального значення відповідно до критеріїв
    min_val: Optional[int] = find_min_value(root)
    print(f"Результат: Найменше значення у дереві дорівнює {min_val}")

if __name__ == "__main__":
    main()
