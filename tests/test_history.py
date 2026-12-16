import pytest
import database.database as database
from services.history_service import HistoryService

@pytest.fixture(autouse=True)
def temporary_database(tmp_path, monkeypatch):
    monkeypatch.setattr(
        database,
        "DB_PATH",
        tmp_path / "history_test.db",
    )

def test_save():
    HistoryService.save("2+2", 4)

    history = HistoryService.get_all()

    assert len(history) == 1
    assert history[0][1] == "2+2"
    assert history[0][2] == "4"
    assert history[0][4] == "Scientific"

def test_save_with_source():
    HistoryService.save("det(A)", 5, source="Matrix")

    history = HistoryService.get_all(source="Matrix")

    assert len(history) == 1
    assert history[0][4] == "Matrix"

def test_search_expression():
    HistoryService.save("2+2", 4)
    HistoryService.save("5*5", 25)

    history = HistoryService.get_all(search="2+2")

    assert len(history) == 1
    assert history[0][1] == "2+2"

def test_search_result():
    HistoryService.save("2+2", 4)
    HistoryService.save("5*5", 25)

    history = HistoryService.get_all(search="25")

    assert len(history) == 1
    assert history[0][2] == "25"

def test_filter_by_source():
    HistoryService.save("2+2", 4, source="Scientific")
    HistoryService.save("det(A)", 5, source="Matrix")

    history = HistoryService.get_all(source="Matrix")

    assert len(history) == 1
    assert history[0][4] == "Matrix"

def test_filter_by_date():
    HistoryService.save("2+2", 4)

    history = HistoryService.get_all(
        start_date="2000-01-01",
        end_date="2100-01-01",
    )

    assert len(history) == 1

def test_delete_single_entry():
    HistoryService.save("2+2", 4)
    entry = HistoryService.get_all()[0]

    deleted = HistoryService.delete(entry[0])

    assert deleted == 1
    assert HistoryService.get_all() == []

def test_delete_nonexistent_entry():
    assert HistoryService.delete(99999) == 0

def test_clear_history():
    HistoryService.save("2+2", 4)
    HistoryService.save("3+3", 6)

    deleted = HistoryService.clear()

    assert deleted == 2
    assert HistoryService.get_all() == []

def test_get_all_newest_first():
    HistoryService.save("1+1", 2)
    HistoryService.save("2+2", 4)

    history = HistoryService.get_all()

    assert history[0][1] == "2+2"
    assert history[1][1] == "1+1"
