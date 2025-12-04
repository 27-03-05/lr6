from purchase_analyzer import (
    read_purchases,
    count_errors,
    total_spent,
    spent_by_category,
    top_n_expensive,
    write_report
)


def main():
    # Путь к входному файлу
    input_file = "purchases.txt"
    
    # Читаем валидные покупки
    print(f"Чтение данных из файла {input_file}...")
    purchases = read_purchases(input_file)
    
    # Считаем ошибки
    errors = count_errors(input_file)
    
    # Выводим статистику в консоль
    print(f"Найдено валидных записей: {len(purchases)}")
    print(f"Найдено ошибок: {errors}")
    
    if purchases:
        # Вычисляем общую сумму
        total = total_spent(purchases)
        print(f"Общая сумма покупок: {total:.2f}")
        
        # Суммы по категориям
        by_category = spent_by_category(purchases)
        print("\nСуммы по категориям:")
        for category, amount in sorted(by_category.items()):
            print(f"  {category}: {amount:.2f}")
        
        # Топ-3 покупки
        top3 = top_n_expensive(purchases, 3)
        print("\nТоп-3 самые дорогие покупки:")
        for i, purchase in enumerate(top3, 1):
            cost = purchase['price'] * purchase['quantity']
            print(f"{i}. {purchase['name']} - {cost:.2f}")
    
    # Создаем отчет в файле
    output_file = "report.txt"
    write_report(purchases, errors, output_file)
    print(f"\nПолный отчет сохранен в файл: {output_file}")


if __name__ == "__main__":
    main()