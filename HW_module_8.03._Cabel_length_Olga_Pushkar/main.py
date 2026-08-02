from typing import List
from heap_service import calculate_min_cost

# ANSI кольорові коди для інтерфейсу
CYAN = "\033[96m"
YELLOW = "\033[93m"
GREEN = "\033[92m"
BOLD = "\033[1m"
RESET = "\033[0m"


def get_user_input() -> List[int]:
    """Запитує у користувача довжини кабелів одним рядком через кому."""
    print(f"{CYAN}{BOLD}=== Програма мінімізації витрат на з'єднання кабелів ==={RESET}")
    print("Введіть довжини кабелів через кому з пробілом.")
    print(f"Приклад введення: {GREEN}4, 6, 8, 12{RESET}\n")

    while True:
        user_input: str = input("Введіть список кабелів: ").strip()

        if not user_input:
            print("Рядок порожній. Будь ласка, введіть дані.")
            continue

        try:
            cleaned_input: str = user_input.lstrip("[").rstrip("]")
            lengths: List[int] = [int(x.strip()) for x in cleaned_input.split(",") if x.strip()]
            
            if any(length <= 0 for length in lengths):
                print("Усі довжини кабелів мають бути більшими за 0. Спробуйте ще раз.")
                continue
                
            return lengths
            
        except ValueError:
            print("Помилка! Переконайтеся, що ви ввели лише цілі числа, розділені комами.")


def main() -> None:
    """Головна функція виконання програми."""
    cable_lengths: List[int] = get_user_input()

    if len(cable_lengths) == 1:
        print(f"\nУ вас лише один кабель довжиною {cable_lengths}. З'єднання не потрібне. Витрати: 0")
        return

    total_cost, history, tree_lines = calculate_min_cost(cable_lengths)

    print(f"\n{CYAN}--- Порядок оптимального об'єднання ---{RESET}")
    for idx, (c1, c2, res) in enumerate(history, 1):
        print(f"Крок {idx}: з'єднуємо ({GREEN}{c1}{RESET}) та ({GREEN}{c2}{RESET}) -> отримано кабель ({YELLOW}{res}{RESET}). Проміжні витрати: {YELLOW}{res}{RESET}")

    print(f"\n🌲 {CYAN}{BOLD}ВІЗУАЛЬНА СХЕМА ОБ'ЄДНАННЯ (ДЕРЕВО):{RESET}")
    print(f"Знизу — початкові кабелі ({GREEN}зелені{RESET}). Зверху в [] — проміжні ({YELLOW}жовті{RESET}).")
    print("-" * 50)
    for line in tree_lines:
        print(line)
    print("-" * 50)

    print(f"\n{GREEN}======================================={RESET}")
    print(f"✅ {BOLD}МІНІМАЛЬНА ЗАГАЛЬНА ВАРТІСТЬ: {CYAN}{total_cost}{RESET}")
    print(f"{GREEN}======================================={RESET}")


if __name__ == "__main__":
    main()
