"""Test del parser dei voti (dati inventati; la risposta reale con voti non e' ancora stata vista)."""
import sys
import types
from pathlib import Path

# api.py importa solo aiohttp/bs4; evitiamo __init__.py (richiede Home Assistant).
pkg = types.ModuleType("axios_famiglia")
pkg.__path__ = [str(Path(__file__).parent.parent / "custom_components" / "axios_famiglia")]
sys.modules["axios_famiglia"] = pkg

from axios_famiglia.api import build_grades, parse_grade_value, parse_grades_period, parse_grades_periods  # noqa: E402


def test_values():
    assert parse_grade_value("7") == 7
    assert parse_grade_value("7,5") == 7.5
    assert parse_grade_value("7+") == 7.25
    assert parse_grade_value("7-") == 6.75
    assert parse_grade_value("7\u00bd") == 7.5
    assert parse_grade_value("7/8") == 7.5
    assert parse_grade_value("7-8") == 7.5
    assert parse_grade_value("Ottimo") is None
    assert parse_grade_value("") is None


def test_empty():
    g = build_grades([])
    assert g["count"] == 0 and g["average"] is None and g["latest"] is None


def test_rows():
    g = build_grades([
        {"data": "10/10/2026", "materia": "MATEMATICA", "tipo": "Scritto", "valutazione": "8"},
        {"Data": "20/10/2026", "Materia": "MATEMATICA", "Tipo": "Orale", "Valutazione": "6+"},
        {"data": "21/10/2026", "materia": "ITALIANO", "tipo": "Orale", "valutazione": "Ottimo"},
        {"foo": "bar"},
    ])
    assert g["count"] == 3
    assert g["latest"]["subject"] == "ITALIANO"
    assert g["average"] == 7.12
    assert g["averages"] == {"MATEMATICA": 7.12}


def test_periods():
    page = ("<select id='fiFrazId'><option value = 'A=' >I Q</option>"
            "<option value = 'B=' selected>II Q</option></select>")
    assert parse_grades_periods(page) == [
        {"id": "A=", "label": "I Q", "selected": False},
        {"id": "B=", "label": "II Q", "selected": True},
    ]
    g = build_grades([
        {"data": "10/10/2026", "materia": "M", "valutazione": "8", "_period": "I Q"},
        {"data": "10/02/2027", "materia": "M", "valutazione": "6", "_period": "II Q"},
    ])
    assert g["period_averages"] == {"I Q": 8.0, "II Q": 6.0} and g["average"] == 7.0


def test_period():
    assert parse_grades_period("<input type='hidden' id='frazione' name='frazione' value='abc=='/>") == "abc=="
    assert parse_grades_period("<div></div>") == ""


def test_real_shape():
    g = build_grades([
        {"data": "18/12/2026", "materia": "GEOGRAFIA", "tipo": "Orale", "valutazione": "OTTI",
         "obiettivi": "Visualizza obiettivi", "docente": "Colucci Stella"},
    ])
    row = g["items"][0]
    assert row["value"] == "OTTI" and row["objectives"] == "" and row["numeric"] is None
    assert g["count"] == 1 and g["average"] is None


def test_comment_field_and_first_non_empty():
    row = {"data": "18/12/2026", "materia": "ITALIANO", "valutazione": "BUON"}
    assert build_grades([{**row, "commento": "Bravo"}])["items"][0]["notes"] == "Bravo"
    # un campo vuoto non deve nascondere quello successivo
    assert build_grades([{**row, "commento": "", "osservazioni": "Ok"}])["items"][0]["notes"] == "Ok"
    assert build_grades([{**row, "commento": "  "}])["items"][0]["notes"] == ""
