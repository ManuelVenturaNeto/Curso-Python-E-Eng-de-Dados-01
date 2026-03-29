import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).with_name("pets.db")
SPECIES = [
    "Cachorro",
    "Gato",
    "Coelho",
    "Tartaruga",
    "Hamster",
    "Papagaio",
    "Peixe",
    "Canario",
    "Porquinho-da-india",
    "Iguana",
]


def init_db():
    with sqlite3.connect(DB_PATH) as conn:
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS pets (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                species TEXT NOT NULL
            )
            """
        )
        conn.commit()


def main():
    init_db()

    with sqlite3.connect(DB_PATH) as conn:
        conn.execute("DELETE FROM pets")
        conn.executemany(
            "INSERT INTO pets (species) VALUES (?)",
            [(species,) for species in SPECIES],
        )
        conn.commit()

    print("Banco populado com 10 especies.")


if __name__ == "__main__":
    main()
