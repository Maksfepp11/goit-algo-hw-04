def total_salary(path):
    try:
        with open(path, "r", encoding="utf-8") as file:
            salaries = []
            for line in file:
                line = line.strip()
                if not line:  
                    continue
                try:
                    name, salary = line.split(",")
                    salaries.append(float(salary))
                except ValueError:
                    continue

            total = sum(salaries)
            if len(salaries) > 0:
                average = total / len(salaries)
            else:
                average = 0
            return total, average

    except FileNotFoundError:
        print(f"Файл '{path}' не знайдено.")

total, average = total_salary("task1.txt")
print("Загальна сума:", total)
print("Середня зарплата:", average)