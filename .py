def read_purchases(path):
    purchases = []
    
    with open(path, 'r', encoding='utf-8') as file:
        for line in file:
            line = line.strip()
            if not line:
                continue
            
            parts = line.split(';')
            if len(parts) != 5:
                continue
            
            date, category, name, price_str, qty_str = parts
            
            # Простые проверки
            if not (len(date) == 10 and date[4] == '-' and date[7] == '-'):
                continue
            
            # Пробуем преобразовать числа
            try:
                price = float(price_str)
                qty = float(qty_str)
            except ValueError:
                continue
            
            # Проверяем на отрицательные значения
            if price < 0 or qty < 0:
                continue
            
            # Добавляем валидную запись
            purchases.append({
                'date': date.strip(),
                'category': category.strip(),
                'name': name.strip(),
                'price': price,
                'quantity': qty
            })
    
    return purchases




def count_errors(path):
    """Возвращает количество пропущенных (невалидных) строк."""
    error_count = 0
    
    with open(path, 'r', encoding='utf-8') as file:
        for line in file:
            line = line.strip()
            if not line:
                continue
            
            parts = line.split(';')
            if len(parts) != 5:
                error_count += 1
                continue
            
            date, category, name, price_str, qty_str = parts
            
            if not (len(date) == 10 and date[4] == '-' and date[7] == '-'):
                error_count += 1
                continue
            
            try:
                price = float(price_str)
                qty = float(qty_str)
                
                if price < 0 or qty < 0:
                    error_count += 1
                    continue
                    
            except ValueError:
                error_count += 1
                continue
    
    return error_count


if __name__ == "__main__":
    # Тестируем
    purchases = read_purchases("purchases.txt")
    errors = count_errors("purchases.txt")
    
    print(f"Валидных записей: {len(purchases)}")
    print(f"Пропущенных строк: {errors}")
    
    # Общее количество строк в файле (для проверки)
    total_lines = sum(1 for line in open("purchases.txt", 'r', encoding='utf-8'))
    print(f"Всего строк в файле: {total_lines}")
    print(f"Сумма проверки: {len(purchases)} + {errors} = {len(purchases) + errors}")



def total_spent(purchases):
 
    total = 0.0
    for p in purchases:
        total += p['price'] * p['quantity']
    return round(total, 2)    


def spent_by_category(purchases):
  
    categories = {}
    
    for p in purchases:
        category = p['category']
        amount = p['price'] * p['quantity']
        
        if category in categories:
            categories[category] += amount
        else:
            categories[category] = amount
    
    # Округляем все суммы до копеек
    for category in categories:
        categories[category] = round(categories[category], 2)
    
    return categories

def top_n_expensive(purchases, n=3):

    if not purchases:
        return []
    
    # Сортируем покупки по убыванию общей стоимости
    sorted_purchases = sorted(
        purchases, 
        key=lambda x: x['price'] * x['quantity'], 
        reverse=True
    )
    
    # Возвращаем первые N элементов
    return sorted_purchases[:n]

def write_report(purchases, errors, out_path):
    
    # Вычисляем необходимые данные
    total = total_spent(purchases)
    by_category = spent_by_category(purchases)
    top3 = top_n_expensive(purchases, 3)
    
    with open(out_path, 'w', encoding='utf-8') as f:
        # Заголовок
        f.write("ОТЧЕТ О ПОКУПКАХ\n")
        f.write("=" * 50 + "\n\n")
        
        # Статистика по строкам
        f.write(f"Обработано валидных записей: {len(purchases)}\n")
        f.write(f"Найдено ошибок в данных: {errors}\n\n")
        
        # Общая сумма
        f.write(f"ОБЩАЯ СУММА ПОКУПОК: {total:.2f}\n\n")
        
        # Суммы по категориям
        f.write("РАСХОДЫ ПО КАТЕГОРИЯМ:\n")
        for category, amount in sorted(by_category.items()):
            f.write(f"  {category}: {amount:.2f}\n")
        f.write("\n")
        
        # Самые дорогие покупки
        f.write("САМЫЕ ДОРОГИЕ ПОКУПКИ (ТОП-3):\n")
        if top3:
            for i, purchase in enumerate(top3, 1):
                cost = purchase['price'] * purchase['quantity']
                f.write(f"{i}. {purchase['name']} ({purchase['category']}) - {cost:.2f}\n")
                f.write(f"   Дата: {purchase['date']}, Цена: {purchase['price']}, Количество: {purchase['quantity']}\n")
        else:
            f.write("Нет данных о покупках\n")


# Нужные импорты предыдущих функций
def total_spent(purchases):
    total = 0.0
    for p in purchases:
        total += p['price'] * p['quantity']
    return round(total, 2)


def spent_by_category(purchases):
    categories = {}
    for p in purchases:
        category = p['category']
        amount = p['price'] * p['quantity']
        if category in categories:
            categories[category] += amount
        else:
            categories[category] = amount
    
    for category in categories:
        categories[category] = round(categories[category], 2)
    
    return categories


def top_n_expensive(purchases, n=3):
    if not purchases:
        return []
    
    sorted_purchases = sorted(
        purchases, 
        key=lambda x: x['price'] * x['quantity'], 
        reverse=True
    )
    
    return sorted_purchases[:n]