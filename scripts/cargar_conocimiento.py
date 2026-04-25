#!/usr/bin/env python3
"""Carga masiva de conocimiento QA desde JSONL/CSV/TXT."""

from __future__ import annotations

import argparse
import csv
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from learning import bulk_upsert_qa


def read_jsonl(path: Path) -> list[tuple[str, str]]:
    rows: list[tuple[str, str]] = []
    for line in path.read_text(encoding="utf-8").splitlines():
        if not line.strip():
            continue
        obj = json.loads(line)
        pregunta = str(obj.get("pregunta", "") or obj.get("texto", "")).strip()
        respuesta = str(obj.get("respuesta", "") or obj.get("respuesta_esperada", "")).strip()
        rows.append((pregunta, respuesta))
    return rows


def read_csv(path: Path) -> list[tuple[str, str]]:
    rows: list[tuple[str, str]] = []
    with path.open("r", encoding="utf-8", newline="") as fh:
        reader = csv.DictReader(fh)
        for item in reader:
            pregunta = str(item.get("pregunta", "")).strip()
            respuesta = str(item.get("respuesta", "")).strip()
            rows.append((pregunta, respuesta))
    return rows


def read_txt(path: Path) -> list[tuple[str, str]]:
    rows: list[tuple[str, str]] = []
    for line in path.read_text(encoding="utf-8").splitlines():
        if not line.strip() or line.strip().startswith("#"):
            continue
        if "\t" in line:
            pregunta, respuesta = line.split("\t", 1)
        elif "|" in line:
            pregunta, respuesta = line.split("|", 1)
        else:
            continue
        rows.append((pregunta.strip(), respuesta.strip()))
    return rows


def main() -> int:
    parser = argparse.ArgumentParser(description="Carga QA en conocimiento_qa")
    parser.add_argument("--input", required=True, help="Ruta de archivo fuente (.jsonl, .csv, .txt)")
    parser.add_argument("--db", default="base_datos.db", help="Ruta de base de datos SQLite")
    parser.add_argument("--source", default="bulk_cli", help="Etiqueta source")
    args = parser.parse_args()

    path = Path(args.input)
    if not path.exists():
        raise SystemExit(f"Archivo no encontrado: {path}")

    suffix = path.suffix.lower()
    if suffix == ".jsonl":
        rows = read_jsonl(path)
    elif suffix == ".csv":
        rows = read_csv(path)
    elif suffix == ".txt":
        rows = read_txt(path)
    else:
        raise SystemExit("Formato no soportado. Usa .jsonl, .csv o .txt")

    result = bulk_upsert_qa(rows, db_path=args.db, source=args.source)
    print(json.dumps(result, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
