def get_cats_info(path):
    cats = []
    try:
        with open(path, "r", encoding="utf-8") as file:
            for line in file:
                line = line.strip() 
                if not line:
                    continue  
                try:
                    cat_id, name, age = line.split(",")
                    cats.append({"id": cat_id, "name": name, "age": age})
                except ValueError:
                    continue
        return cats
    except FileNotFoundError:
        print(f"Файл '{path}' не знайдено.")

cats_info = get_cats_info("task2.txt")
print(cats_info)
