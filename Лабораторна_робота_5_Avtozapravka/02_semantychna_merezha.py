# Лабораторна робота № 5
# Варіант 4. Предметна область: «Автозаправка»
# Семантична мережа — орієнтований граф понять і відносин.

from collections import deque, defaultdict


class SemanticNetwork:
    def __init__(self):
        self.edges = defaultdict(list)

    def add(self, source, relation, target):
        self.edges[source].append((relation, target))

    def show(self):
        print("\nСЕМАНТИЧНА МЕРЕЖА АЗС")
        print("-" * 65)
        for source, links in self.edges.items():
            for relation, target in links:
                print(f"{source:24} --[{relation}]--> {target}")

    def neighbors(self, node):
        return self.edges.get(node, [])

    def find_path(self, start, goal):
        """Пошук шляху між поняттями в орієнтованому графі."""
        queue = deque([(start, [start])])
        visited = {start}
        while queue:
            current, path = queue.popleft()
            if current == goal:
                return path
            for _, target in self.neighbors(current):
                if target not in visited:
                    visited.add(target)
                    queue.append((target, path + [target]))
        return None

    def describe(self, node):
        print(f"\nЗв'язки поняття «{node}»:")
        links = self.neighbors(node)
        if not links:
            print("Вихідних зв'язків не знайдено.")
            return
        for relation, target in links:
            print(f"- {relation}: {target}")


def build_network():
    net = SemanticNetwork()

    # Абстрактні поняття та їх атрибути.
    net.add("Автозаправка", "має частину", "Паливна колонка")
    net.add("Автозаправка", "має частину", "Резервуар")
    net.add("Автозаправка", "має частину", "Каса")
    net.add("Автозаправка", "обслуговує", "Клієнт")
    net.add("Клієнт", "керує", "Автомобіль")
    net.add("Автомобіль", "під'їжджає до", "Паливна колонка")
    net.add("Клієнт", "обирає", "Вид пального")
    net.add("Паливна колонка", "відпускає", "Пальне")
    net.add("Резервуар", "зберігає", "Пальне")
    net.add("Клієнт", "замовляє", "Кількість пального")
    net.add("Каса", "приймає", "Оплата")
    net.add("Оплата", "підтверджує", "Замовлення")
    net.add("Замовлення", "є підставою для", "Заправлення")
    net.add("Заправлення", "завершується видачею", "Чек")

    # Атрибутивні відносини.
    net.add("Вид пального", "має приклад", "А-95")
    net.add("Вид пального", "має приклад", "Дизель")
    net.add("Оплата", "має спосіб", "Готівка")
    net.add("Оплата", "має спосіб", "Банківська картка")
    net.add("Пальне", "має одиницю виміру", "Літр")
    net.add("Чек", "містить", "Сума оплати")

    # Конкретний приклад ситуації.
    net.add("Клієнт Петро", "є екземпляром", "Клієнт")
    net.add("Автомобіль Петра", "є екземпляром", "Автомобіль")
    net.add("Автомобіль Петра", "використовує", "А-95")
    net.add("Клієнт Петро", "обирає", "А-95")
    net.add("Клієнт Петро", "оплачує через", "Банківська картка")
    net.add("Замовлення Петра", "є екземпляром", "Замовлення")
    net.add("Замовлення Петра", "містить", "30 літрів")
    net.add("Заправлення Петра", "є екземпляром", "Заправлення")
    net.add("Заправлення Петра", "виконується для", "Автомобіль Петра")

    return net


def main():
    net = build_network()
    net.show()

    while True:
        print("\nМЕНЮ")
        print("1 — переглянути зв'язки поняття")
        print("2 — знайти шлях між поняттями")
        print("3 — показати приклад проходження від клієнта до чека")
        print("0 — вихід")
        choice = input("Ваш вибір: ").strip()

        if choice == "1":
            node = input("Введіть назву поняття (наприклад, Клієнт Петро): ").strip()
            net.describe(node)
        elif choice == "2":
            start = input("Початкове поняття: ").strip()
            goal = input("Кінцеве поняття: ").strip()
            path = net.find_path(start, goal)
            if path:
                print("Знайдений шлях:")
                print(" -> ".join(path))
            else:
                print("Шлях не знайдено. Перевірте назви понять і напрямок зв'язків.")
        elif choice == "3":
            path = net.find_path("Клієнт Петро", "Чек")
            if path:
                print(" -> ".join(path))
                print("Висновок: клієнт оформлює замовлення, проходить заправлення та отримує чек.")
            else:
                print("Шлях не знайдено.")
        elif choice == "0":
            print("Роботу завершено.")
            break
        else:
            print("Невірний пункт меню.")


if __name__ == "__main__":
    main()
