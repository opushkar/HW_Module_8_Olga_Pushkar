import heapq
from typing import List, Tuple, Dict, Any

# ANSI кольорові коди
GREEN = "\033[92m"
YELLOW = "\033[93m"
RESET = "\033[0m"


def calculate_min_cost(cable_lengths: List[int]) -> Tuple[int, List[Tuple[int, int, int]], List[str]]:
    """Обчислює мінімальну вартість об'єднання кабелів та генерує кольорове текстове дерево.

    :param cable_lengths: Список довжин кабелів.
    :return: Кортеж (загальна вартість, історія з'єднань, рядки візуального дерева).
    """
    if len(cable_lengths) < 2:
        return 0, [], ["У вас лише один кабель або порожній список. Дерево не побудовано."]

    heap: List[Tuple[int, int]] = []
    nodes: Dict[int, Dict[str, Any]] = {}
    node_id_counter = 0

    # Початкові кабелі фарбуємо в зелений колір
    for length in cable_lengths:
        heapq.heappush(heap, (length, node_id_counter))
        nodes[node_id_counter] = {
            "label": f"{GREEN}{length}{RESET}", 
            "raw_len": len(str(length)),  # Зберігаємо чисту довжину для розрахунку відступів
            "left": None, 
            "right": None
        }
        node_id_counter += 1

    total_cost: int = 0
    history: List[Tuple[int, int, int]] = []

    while len(heap) > 1:
        len1, id1 = heapq.heappop(heap)
        len2, id2 = heapq.heappop(heap)

        current_cost = len1 + len2
        total_cost += current_cost
        history.append((len1, len2, current_cost))

        parent_id = node_id_counter
        node_id_counter += 1
        
        # Об'єднані проміжні кабелі фарбуємо в жовтий колір
        nodes[parent_id] = {
            "label": f"{YELLOW}[{current_cost}]{RESET}", 
            "raw_len": len(str(current_cost)) + 2, # +2 символи для дужок []
            "left": id1, 
            "right": id2
        }
        
        heapq.heappush(heap, (current_cost, parent_id))

    root_id = heap[0][1]

    def render_tree(node_idx: int) -> List[Tuple[str, int]]:
        # Повертає список кортежів: (рядок з ANSI-кодами, реальна видима ширина рядка)
        node = nodes[node_idx]
        if node["left"] is None and node["right"] is None:
            return [(node["label"], node["raw_len"])]

        left_lines = render_tree(node["left"])
        right_lines = render_tree(node["right"])

        left_width = max(w for _, w in left_lines)
        right_width = max(w for _, w in right_lines)
        node_width = node["raw_len"]

        gap = 2
        
        # Центрування батьківського вузла над відгалуженнями
        first_line = " " * (left_width + gap // 2) + node["label"] + " " * (right_width + gap // 2)
        first_line_width = left_width + gap // 2 + node_width + right_width + gap // 2
        
        left_arm = " " * (left_width // 2) + "┌" + "─" * (left_width - left_width // 2 - 1 + gap // 2)
        right_arm = "─" * (right_width // 2 + gap // 2) + "┐" + " " * (right_width - right_width // 2 - 1)
        second_line = left_arm + "┴" + " " * (node_width - 2 if node_width > 2 else 0) + "┴" + right_arm
        second_line_width = len(second_line)

        results = [(first_line, first_line_width), (second_line, second_line_width)]
        max_depth = max(len(left_lines), len(right_lines))
        
        for i in range(max_depth):
            left_part, l_w = left_lines[i] if i < len(left_lines) else ("", 0)
            right_part, r_w = right_lines[i] if i < len(right_lines) else ("", 0)
            
            # Додаємо звичайні пробіли до реальної видимої ширини лівої частини
            padding = " " * (left_width - l_w)
            middle_space = " " * (node_width + gap - 1)
            
            combined_line = left_part + padding + middle_space + right_part
            combined_width = left_width + (node_width + gap - 1) + r_w
            results.append((combined_line, combined_width))

        return results

    tree_visual_data = render_tree(root_id)
    # Повертаємо лише рядки (без інформації про ширину, яка потрібна була для рекурсії)
    tree_visual = [line for line, _ in tree_visual_data]
    
    return total_cost, history, tree_visual
