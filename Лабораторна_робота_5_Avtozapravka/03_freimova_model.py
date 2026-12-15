# Лабораторна робота № 5
# Варіант 4. Предметна область: «Автозаправка»
# Фреймова модель: фрейми-прототипи, спадкоємці, екземпляри,
# фрейми-ситуації та сценарій обслуговування клієнта.

class Frame:
    def __init__(self, name, parent=None, slots=None):
        self.name = name
        self.parent = parent
        self.slots = slots or {}

    def get_slot(self, slot_name):
        # Спочатку шукаємо значення в поточному фреймі,
        # потім отримуємо його від батьківського фрейму (АКО).
        if slot_name in self.slots and self.slots[slot_name]["value"] is not None:
            return self.slots[slot_name]["value"]
        if self.parent:
            return self.parent.get_slot(slot_name)
        return None

    def set_slot(self, slot_name, value, method="Із зовнішніх джерел"):
        old_value = self.slots.get(slot_name, {}).get("value")
        self.slots[slot_name] = {"value": value, "method": method}
        # Демон IF-ADDED — процедура після додавання значення.
        if value is not None and value != old_value:
            print(f"[IF-ADDED] У фреймі «{self.name}» змінено слот «{slot_name}»: {value}")

    def show(self):
        print(f"\nФрейм: {self.name}")
        print(f"АКО (батьківський фрейм): {self.parent.name if self.parent else 'немає'}")
        all_slots = {}
        if self.parent:
            all_slots.update(self.parent.all_slots())
        all_slots.update(self.slots)
        for name, data in all_slots.items():
            value = data.get("value")
            method = data.get("method", "Через наслідування")
            print(f"  {name:22} = {value!s:25} | {method}")

    def all_slots(self):
        result = self.parent.all_slots() if self.parent else {}
        result.update(self.slots)
        return result


def slot(value=None, method="За замовчуванням"):
    return {"value": value, "method": method}


def main():
    print("=" * 65)
    print("ФРЕЙМОВА МОДЕЛЬ АЗС — ОБСЛУГОВУВАННЯ КЛІЄНТА")
    print("=" * 65)

    # 1. Фрейми-прототипи.
    person = Frame("ЛЮДИНА", slots={
        "Ім'я": slot(None, "Із зовнішніх джерел"),
        "Вік": slot(None, "Із зовнішніх джерел"),
        "Контакт": slot(None, "Із зовнішніх джерел"),
    })
    gas_station = Frame("АВТОЗАПРАВКА", slots={
        "Назва": slot("АЗС «Енергія»", "Із зовнішніх джерел"),
        "Адреса": slot("вул. Центральна, 10", "Із зовнішніх джерел"),
        "Графік роботи": slot("цілодобово", "За замовчуванням"),
        "Види пального": slot(["А-95", "Дизель", "Газ"], "Із зовнішніх джерел"),
    })
    vehicle = Frame("АВТОМОБІЛЬ", slots={
        "Марка": slot(None, "Із зовнішніх джерел"),
        "Номер": slot(None, "Із зовнішніх джерел"),
        "Об'єм бака, л": slot(None, "Із зовнішніх джерел"),
    })

    # 2. Фрейми-ролі, які успадковують слоти прототипів.
    client = Frame("КЛІЄНТ", parent=person, slots={
        "Статус": slot("Звичайний клієнт", "За замовчуванням"),
        "Спосіб оплати": slot("Готівка", "За замовчуванням"),
    })

    # 3. Конкретні фрейми-екземпляри.
    customer_name = input("Введіть ім'я клієнта [Олександр]: ").strip() or "Олександр"
    fuel_type = input("Вид пального (А-95/Дизель/Газ) [А-95]: ").strip() or "А-95"
    payment = input("Спосіб оплати (Готівка/Картка) [Картка]: ").strip() or "Картка"
    try:
        liters = float((input("Кількість літрів [30]: ").strip() or "30").replace(",", "."))
        if liters <= 0:
            raise ValueError
    except ValueError:
        print("Некоректна кількість. Встановлено 30 літрів.")
        liters = 30.0

    client_instance = Frame(f"КЛІЄНТ {customer_name}", parent=client, slots={
        "Ім'я": slot(customer_name, "Із зовнішніх джерел"),
        "Статус": slot("Звичайний клієнт", "За замовчуванням"),
        "Спосіб оплати": slot(payment, "Із зовнішніх джерел"),
    })
    car_instance = Frame("АВТОМОБІЛЬ КЛІЄНТА", parent=vehicle, slots={
        "Марка": slot("Toyota", "Із зовнішніх джерел"),
        "Номер": slot("АА0000АА", "Із зовнішніх джерел"),
        "Об'єм бака, л": slot(50, "Із зовнішніх джерел"),
    })
    station_instance = Frame("АЗС «ЕНЕРГІЯ»", parent=gas_station, slots={})

    # 4. Фрейм-ситуація — замовлення та заправлення.
    order = Frame("ЗАМОВЛЕННЯ ПАЛЬНОГО", slots={
        "Клієнт": slot(client_instance.name, "Із зовнішніх джерел"),
        "Автомобіль": slot(car_instance.name, "Із зовнішніх джерел"),
        "Вид пального": slot(fuel_type, "Із зовнішніх джерел"),
        "Кількість, л": slot(liters, "Із зовнішніх джерел"),
        "Спосіб оплати": slot(payment, "Із зовнішніх джерел"),
        "Сума, грн": slot(round(liters * 60.0, 2), "За формулою (літри × ціна)"),
        "Статус": slot("Створено", "За замовчуванням"),
    })

    # 5. Демон IF-NEEDED — запит значення, якщо його не задано.
    def get_required(frame, name):
        value = frame.get_slot(name)
        if value is None:
            value = input(f"[IF-NEEDED] Введіть значення слота «{name}»: ")
            frame.set_slot(name, value, "Через приєднану процедуру")
        return value

    print("\n--- Фрейми-прототипи та спадкоємці ---")
    person.show()
    client.show()
    vehicle.show()
    station_instance.show()

    print("\n--- Фрейм-ситуація ---")
    order.show()

    print("\n--- Сценарій обслуговування ---")
    scenes = [
        "Сцена 1: прибуття клієнта на АЗС",
        "Сцена 2: вибір виду пального",
        "Сцена 3: під'їзд автомобіля до колонки",
        "Сцена 4: визначення кількості пального",
        "Сцена 5: заправлення автомобіля",
        "Сцена 6: оплата замовлення",
        "Сцена 7: видача чека та завершення обслуговування",
    ]
    for scene in scenes:
        print(" -", scene)

    print("\n--- Перевірка слотів і наслідування ---")
    print("Ім'я клієнта:", get_required(client_instance, "Ім'я"))
    print("Статус клієнта (успадковано):", client_instance.get_slot("Статус"))
    print("Графік роботи АЗС (успадковано):", station_instance.get_slot("Графік роботи"))
    print("Сума замовлення:", order.get_slot("Сума, грн"), "грн")

    order.set_slot("Статус", "Виконано", "Через приєднану процедуру")
    print("\nПідсумок: замовлення оформлено, клієнт обслужений.")


if __name__ == "__main__":
    main()
