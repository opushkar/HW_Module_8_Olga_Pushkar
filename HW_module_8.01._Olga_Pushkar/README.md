# AVL Tree Minimum Value Finder

Цей проєкт реалізує AVL-дерево та алгоритм пошуку найменшого значення в ньому.

## 🛠 Інструкція із запуску

1. **Створення та активація віртуального середовища venv:**
   ```bash
   python -m venv venv
   # Для Windows:
   venv\Scripts\activate
   # Для Linux/MacOS:
   source venv/bin/activate
   ```

2. **Встановлення залежностей:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Запуск програми:**
   ```bash
   python main.py
   ```

## 📝 Критерії виконання
* Проєкт розділений на логічні модулі (`tree.py`, `operations.py`).
* Усі функції та класи мають **type annotations** (анотації типів).
* Алгоритм `find_min_value` працює за час $O(\log n)$ завдяки властивостям збалансованого дерева пошуку, знаходячи крайній лівий вузол.
