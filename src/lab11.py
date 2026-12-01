"""
Лабораторна робота № 11: Використання pandas для обробки табличних даних
Варіант: 12
"""

import os
import subprocess
import sys

# Автоматична перевірка наявності бібліотеки pandas
try:
    import pandas as pd
except ImportError:
    print("[!] Бібліотеку pandas не знайдено. Встановлюю автоматично...")
    subprocess.check_call([sys.executable, "-m", "pip", "install", "pandas"])
    import pandas as pd

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
CSV_PATH = os.path.join(BASE_DIR, "sales_data.csv")


def main() -> None:
    print("=" * 75)
    print("  ЛАБОРАТОРНА РОБОТА № 11: PANDAS (Варіант 12)")
    print("=" * 75)

    # --- Завдання для всіх варіантів ---
    # 1. Завантажити дані з файлу sales_data.csv у DataFrame
    df = pd.read_csv(CSV_PATH, parse_dates=["date"])
    print("\n[+] Дані успішно завантажено з sales_data.csv.")

    # 2. Вивести перші 5 рядків, загальну інформацію та статистичні характеристики
    print("\n--- Перші 5 рядків DataFrame ---")
    print(df.head())

    print("\n--- Загальна інформація про DataFrame ---")
    df.info()

    print("\n--- Статистичні характеристики числових стовпців ---")
    print(df.describe())

    # --- Індивідуальне завдання (Варіант 12) ---
    # 1. Вибрати рядки з 10 по 20 (включно)
    rows_10_20 = df.iloc[10:21]
    print("\n--- 1. Рядки з 10 по 20 (включно) ---")
    print(rows_10_20)

    # 2. Відсортувати дані за price у порядку спадання
    sorted_by_price = df.sort_values(by="price", ascending=False)
    print("\n--- 2. Дані, відсортовані за price у порядку спадання (перші 10) ---")
    print(sorted_by_price.head(10))

    # 3. Згрупувати дані за product_id та обчислити максимальну кількість quantity в одному замовленні
    max_quantity_per_product = (
        df.groupby("product_id")["quantity"].max().reset_index()
    )
    max_quantity_per_product.rename(columns={"quantity": "max_quantity"}, inplace=True)
    print("\n--- 3. Максимальна кількість quantity для кожного product_id ---")
    print(max_quantity_per_product)

    # 4. Додати стовпець total_amount, що дорівнює добутку quantity та price
    df["total_amount"] = df["quantity"] * df["price"]
    print("\n--- 4. Дані з доданим стовпцем total_amount (перші 5 рядків) ---")
    print(df.head())

    # 5. Видалити дублікати за стовпцем order_id, залишаючи останній рядок з кожним order_id
    df_cleaned = df.drop_duplicates(subset=["order_id"], keep="last").copy()
    print(f"\n--- 5. Дублікати за order_id видалено (залишилось рядків: {len(df_cleaned)}) ---")

    # 6. Заповнити пропущені значення в store_id попереднім значенням (forward fill)
    df_cleaned["store_id"] = df_cleaned["store_id"].ffill()
    print("\n--- 6. Пропущені значення в store_id заповнено методом forward fill ---")
    print(f"Кількість пропусків у store_id після ffill(): {df_cleaned['store_id'].isna().sum()}")

    # 7. Створити зведену таблицю: рядки — product_id, стовпці — store_id, комірки — мінімальна price
    pivot = df_cleaned.pivot_table(
        values="price",
        index="product_id",
        columns="store_id",
        aggfunc="min",
    )
    print("\n--- 7. Зведена таблиця (мінімальна ціна price по product_id та store_id) ---")
    print(pivot)


if __name__ == "__main__":
    try:
        main()
    except FileNotFoundError:
        print(f"\n[ПОМИЛКА]: Файл 'sales_data.csv' не знайдено у папці: {BASE_DIR}")
    except Exception as err:
        print(f"\n[ПОМИЛКА ВИКОНАННЯ]: {err}")
    finally:
        input("\nНатисніть Enter для виходу з програми...")
