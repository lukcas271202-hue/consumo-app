import os
from typing import Literal

import mysql.connector
from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field

load_dotenv()

app = FastAPI(title="API Consumo de Energía y Agua")
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:4200"],
    allow_methods=["*"],
    allow_headers=["*"],
)


class Lectura(BaseModel):
    servicio: Literal["energia", "agua"]
    periodo: str = Field(pattern=r"^\d{4}-\d{2}$")  # AAAA-MM
    lectura_anterior: float = Field(ge=0)
    lectura_actual: float = Field(ge=0)


def conectar():
    return mysql.connector.connect(
        host=os.getenv("DB_HOST", "localhost"),
        user=os.getenv("DB_USER", "root"),
        password=os.getenv("DB_PASSWORD", ""),
        database=os.getenv("DB_NAME", "consumo_db"),
    )


def calcular_total(consumo: float, valor_unidad: float, cargo_fijo: float) -> float:
    return round(consumo * valor_unidad + cargo_fijo, 2)


@app.get("/api/consumos")
def listar():
    with conectar() as conn, conn.cursor(dictionary=True) as cur:
        cur.execute("""SELECT c.*, t.unidad FROM consumos c
                       JOIN tarifas t ON t.servicio = c.servicio
                       ORDER BY c.id DESC""")
        return cur.fetchall()


@app.post("/api/consumos", status_code=201)
def registrar(lectura: Lectura):
    if lectura.lectura_actual < lectura.lectura_anterior:
        raise HTTPException(400, "La lectura actual no puede ser menor que la anterior")

    with conectar() as conn, conn.cursor(dictionary=True) as cur:
        cur.execute("SELECT * FROM tarifas WHERE servicio = %s", (lectura.servicio,))
        tarifa = cur.fetchone()

        consumo = round(lectura.lectura_actual - lectura.lectura_anterior, 2)
        total = calcular_total(consumo, float(tarifa["valor_unidad"]), float(tarifa["cargo_fijo"]))

        cur.execute(
            """INSERT INTO consumos
               (servicio, periodo, lectura_anterior, lectura_actual, consumo, total)
               VALUES (%s, %s, %s, %s, %s, %s)""",
            (lectura.servicio, lectura.periodo, lectura.lectura_anterior,
             lectura.lectura_actual, consumo, total),
        )
        conn.commit()

    return {**lectura.model_dump(), "unidad": tarifa["unidad"], "consumo": consumo, "total": total}
