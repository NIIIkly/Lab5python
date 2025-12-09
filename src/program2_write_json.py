# Програма 2: запис в json кириличних літер

import json
from pathlib import Path

def main():
    people = {
        "Лесь": ["Микола", "Олександрович", 2005],
        "Шевченко": ["Тарас", "Григорович", 1814],
        "Франко": ["Іван", "Якович", 1856],
        "Лесяк": ["Олена", "Петрівна", 1999],
        "Коваль": ["Андрій", "Ігорович", 2001],
        "Іваненко": ["Ірина", "Сергіївна", 2003],
        "Їжак": ["Євген", "Михайлович", 1998],
        "Єрмак": ["Ілля", "Остапович", 2002],
        "Гончар": ["Оксана", "Валеріївна", 2000],
        "Білик": ["Світлана", "Юріївна", 1995]
    }

    out_path = Path("data") / "people.json"
    out_path.parent.mkdir(parents=True, exist_ok=True)

    with out_path.open("w", encoding="utf-8") as f:
        json.dump(people, f, ensure_ascii=False, indent=4)

    print(f"JSON файл створено: {out_path.resolve()}")

if __name__ == "__main__":
    main()