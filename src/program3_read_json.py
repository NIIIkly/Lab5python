# Програма 3: читання із json кириличних літер

import json
from pathlib import Path

def main():
    in_path = Path("data") / "people.json"

    with in_path.open("r", encoding="utf-8") as f:
        people = json.load(f)

    print("Записи з JSON:")
    for surname, data in people.items():
        name, patronymic, year = data
        print(f"{surname}: {name} {patronymic}, {year} р.н.")

if __name__ == "__main__":
    main()