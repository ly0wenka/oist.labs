# Лабораторна робота № 5
# Варіант 4. Предметна область: «Автозаправка»
# Продукційна модель: правила «ЯКЩО ..., ТО ...» та прямий логічний висновок.

def get_yes_no(question):
    while True:
        answer = input(question + " (так/ні): ").strip().lower()
        if answer in ("так", "т", "yes", "y"):
            return True
        if answer in ("ні", "н", "no", "n"):
            return False
        print("Введіть «так» або «ні».")


def get_float(question, minimum=0):
    while True:
        try:
            value = float(input(question).replace(",", "."))
            if value >= minimum:
                return value
            print(f"Значення має бути не менше {minimum}.")
        except ValueError:
            print("Введіть число.")


def main():
    print("=" * 60)
    print("ПРОДУКЦІЙНА МОДЕЛЬ АЗС — ОБСЛУГОВУВАННЯ КЛІЄНТА")
    print("=" * 60)

    facts = {
        "client_arrived": True,
        "fuel_available": get_yes_no("Чи є потрібне пальне на АЗС?"),
        "payment_method_selected": get_yes_no("Чи обрав клієнт спосіб оплати?"),
        "vehicle_at_pump": get_yes_no("Чи під'їхав автомобіль до колонки?"),
        "tank_capacity_ok": get_yes_no("Чи відповідає обсяг замовлення місткості бака?"),
        "payment_confirmed": False,
        "fuel_dispensed": False,
        "receipt_issued": False,
    }
    amount = get_float("Введіть кількість пального (літрів): ", 0.1)
    price = get_float("Введіть ціну за 1 літр (грн): ", 0.01)
    facts["total_cost"] = round(amount * price, 2)

    # Кожне правило має умови та факт, який додається після спрацювання.
    rules = [
        ("R1", "Клієнт прибув на АЗС",
         lambda f: f.get("client_arrived") is True,
         ("service_started", True),
         "Розпочати обслуговування клієнта."),
        ("R2", "Автомобіль біля колонки та пальне є в наявності",
         lambda f: f.get("vehicle_at_pump") and f.get("fuel_available"),
         ("refueling_allowed", True),
         "Дозволити заправлення."),
        ("R3", "Обсяг замовлення відповідає місткості бака",
         lambda f: f.get("tank_capacity_ok"),
         ("order_valid", True),
         "Підтвердити обсяг замовлення."),
        ("R4", "Спосіб оплати обрано",
         lambda f: f.get("payment_method_selected"),
         ("payment_ready", True),
         "Підготувати оплату."),
        ("R5", "Заправлення дозволено, замовлення коректне й оплату підтверджено",
         lambda f: f.get("refueling_allowed") and f.get("order_valid")
                   and f.get("payment_confirmed"),
         ("fuel_dispensed", True),
         "Видати пальне клієнту."),
        ("R6", "Пальне видано",
         lambda f: f.get("fuel_dispensed"),
         ("receipt_issued", True),
         "Сформувати та видати чек."),
        ("R7", "Усі умови для заправлення виконані",
         lambda f: f.get("refueling_allowed") and f.get("order_valid")
                   and f.get("payment_ready"),
         ("payment_confirmed", True),
         "Підтвердити оплату (демонстраційне правило)."),
    ]

    print("\n--- База початкових фактів ---")
    for key, value in facts.items():
        print(f"{key}: {value}")

    print("\n--- Робота механізму логічного висновку ---")
    changed = True
    fired = set()
    while changed:
        changed = False
        for rule_id, description, condition, conclusion, action in rules:
            if rule_id not in fired and condition(facts):
                key, value = conclusion
                facts[key] = value
                fired.add(rule_id)
                changed = True
                print(f"{rule_id}: ЯКЩО {description}, ТО {action}")
                print(f"     Новий факт: {key} = {value}")

    print("\n--- Результат обслуговування ---")
    if facts.get("receipt_issued"):
        print("ОБСЛУГОВУВАННЯ ЗАВЕРШЕНО УСПІШНО.")
        print(f"Кількість пального: {amount:.2f} л")
        print(f"До сплати: {facts['total_cost']:.2f} грн")
        print("Клієнту видано пальне та чек.")
    else:
        print("ОБСЛУГОВУВАННЯ НЕ ЗАВЕРШЕНО.")
        if not facts["fuel_available"]:
            print("- Потрібного пального немає в наявності.")
        if not facts["vehicle_at_pump"]:
            print("- Автомобіль не під'їхав до колонки.")
        if not facts["tank_capacity_ok"]:
            print("- Некоректний обсяг замовлення.")
        if not facts["payment_method_selected"]:
            print("- Не обрано спосіб оплати.")
        print("Після усунення перешкод процедуру можна повторити.")

    print("\nАктивовані правила:", ", ".join(sorted(fired)) if fired else "немає")


if __name__ == "__main__":
    main()
