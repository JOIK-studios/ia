"""Aprendizaje simple de preguntas/respuestas para acelerar carga manual."""

from __future__ import annotations

from typing import Iterable

from db import DB_PATH, execute, fetch_all, init_db


def normalize_question(text: str) -> str:
    return " ".join((text or "").strip().lower().split())


def upsert_qa(pregunta: str, respuesta: str, *, db_path: str = DB_PATH, source: str = "manual") -> dict:
    init_db(db_path)

    pregunta_limpia = (pregunta or "").strip()
    respuesta_limpia = (respuesta or "").strip()
    pregunta_norm = normalize_question(pregunta_limpia)

    if not pregunta_norm:
        return {"ok": False, "error": "Pregunta vacía"}
    if not respuesta_limpia:
        return {"ok": False, "error": "Respuesta vacía"}

    execute(
        """
        INSERT INTO conocimiento_qa (pregunta, pregunta_norm, respuesta, source)
        VALUES (?, ?, ?, ?)
        ON CONFLICT(pregunta_norm)
        DO UPDATE SET pregunta=excluded.pregunta, respuesta=excluded.respuesta, source=excluded.source
        """,
        (pregunta_limpia, pregunta_norm, respuesta_limpia, source),
        db_path=db_path,
    )
    return {"ok": True, "pregunta_norm": pregunta_norm}


def bulk_upsert_qa(rows: Iterable[tuple[str, str]], *, db_path: str = DB_PATH, source: str = "bulk") -> dict:
    inserted = 0
    errors: list[str] = []
    for idx, (pregunta, respuesta) in enumerate(rows, start=1):
        result = upsert_qa(pregunta, respuesta, db_path=db_path, source=source)
        if result.get("ok"):
            inserted += 1
        else:
            errors.append(f"fila {idx}: {result.get('error')}")
    return {"ok": True, "inserted": inserted, "errors": errors}


def answer_for(question: str, *, db_path: str = DB_PATH) -> str | None:
    init_db(db_path)
    norm = normalize_question(question)
    if not norm:
        return None

    rows = fetch_all(
        "SELECT respuesta FROM conocimiento_qa WHERE pregunta_norm = ? ORDER BY id DESC LIMIT 1",
        (norm,),
        db_path=db_path,
    )
    if not rows:
        return None
    return str(rows[0]["respuesta"])
