import sqlite3
from pathlib import Path

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import uvicorn

DB_PATH = Path(__file__).with_name("pets.db")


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


class PetCreate(BaseModel):
    species: str


class PetUpdate(BaseModel):
    species: str


class PetDatabase:
    def __init__(self, db_path: Path):
        self.db_path = db_path

    def _connect(self):
        conn = sqlite3.connect(self.db_path)
        conn.row_factory = sqlite3.Row
        return conn

    def get_by_id(self, pet_id: int):
        with self._connect() as conn:
            row = conn.execute(
                "SELECT id, species FROM pets WHERE id = ?",
                (pet_id,),
            ).fetchone()
            return dict(row) if row else None

    def create(self, species: str):
        with self._connect() as conn:
            cursor = conn.execute(
                "INSERT INTO pets (species) VALUES (?)",
                (species,),
            )
            conn.commit()
            return {"id": cursor.lastrowid, "species": species}

    def delete(self, pet_id: int):
        with self._connect() as conn:
            cursor = conn.execute("DELETE FROM pets WHERE id = ?", (pet_id,))
            conn.commit()
            return cursor.rowcount > 0

    def update(self, pet_id: int, species: str):
        with self._connect() as conn:
            cursor = conn.execute(
                "UPDATE pets SET species = ? WHERE id = ?",
                (species, pet_id),
            )
            conn.commit()

            if cursor.rowcount == 0:
                return None

        return self.get_by_id(pet_id)


init_db()
database = PetDatabase(DB_PATH)
app = FastAPI(title="MOD_006")


@app.get("/pets/{pet_id}")
def get_pet(pet_id: int):
    pet = database.get_by_id(pet_id)
    if pet is None:
        raise HTTPException(status_code=404, detail="Pet nao encontrado.")
    return {"species": pet["species"]}


@app.post("/pets")
def create_pet(body: PetCreate):
    return database.create(body.species)


@app.delete("/pets/{pet_id}")
def delete_pet(pet_id: int):
    deleted = database.delete(pet_id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Pet nao encontrado.")
    return {"message": "Pet removido com sucesso."}


@app.put("/pets/{pet_id}")
def update_pet(pet_id: int, body: PetUpdate):
    pet = database.update(pet_id, body.species)
    if pet is None:
        raise HTTPException(status_code=404, detail="Pet nao encontrado.")
    return pet


if __name__ == "__main__":
    uvicorn.run("run:app", host="0.0.0.0", port=8000)
