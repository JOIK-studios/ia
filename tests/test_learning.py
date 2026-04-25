from pathlib import Path

from db import fetch_all, init_db
from learning import answer_for, bulk_upsert_qa, upsert_qa
from orchestrator import handle_turn


def test_upsert_y_lookup(tmp_path: Path):
    db_path = str(tmp_path / "qa.db")
    init_db(db_path)

    r = upsert_qa("cuantos dias tiene la semana", "7", db_path=db_path)
    assert r["ok"] is True

    assert answer_for("Cuantos   dias tiene la semana", db_path=db_path) == "7"


def test_bulk_upsert_y_respuesta_desde_orquestador(tmp_path: Path):
    db_path = str(tmp_path / "qa.db")
    init_db(db_path)

    result = bulk_upsert_qa(
        [
            ("capital de francia", "París"),
            ("cuantos dias tiene la semana", "7"),
        ],
        db_path=db_path,
        source="test",
    )
    assert result["inserted"] == 2

    turn = handle_turn("cuantos dias tiene la semana", db_path=db_path)
    assert turn["ok"] is True
    assert turn["intent"] == "qa_aprendida"
    assert turn["response"] == "7"

    rows = fetch_all("SELECT pregunta_norm, respuesta FROM conocimiento_qa ORDER BY id", db_path=db_path)
    assert len(rows) == 2
    assert rows[1]["respuesta"] == "7"
