from typing import Optional
from tree_modules.avl_tree import AVLNode, insert
from tree_modules.algorithms import calculate_tree_sum

def main() -> None:
    # Створення кореня дерева
    root: Optional[AVLNode] = None
    
    # Ключі для вставки в AVL-дерево
    keys_to_insert = [10, 20, 30, 40, 50, 25]
    
    print(f"Вставлення ключів у дерево: {keys_to_insert}")
    for key in keys_to_insert:
        root = insert(root, key)

    # Обчислення суми значень
    total_sum: int = calculate_tree_sum(root)
    
    # Очікувана сума: 10 + 20 + 30 + 40 + 50 + 25 = 175
    print(f"Сума всіх значень у AVL-дереві: {total_sum}")
    
    # Перевірка результату
    expected_sum = sum(keys_to_insert)
    assert total_sum == expected_sum, f"Помилка! Очікувалось {expected_sum}, отримано {total_sum}"
    print("Перевірка успішна! Алгоритм працює правильно.")

if __name__ == "__main__":
    main()
