import importlib
import app as hello_app


def test_home_route_uses_temporary_data_dir(tmp_path, monkeypatch):
    monkeypatch.setenv("DATA_DIR", str(tmp_path))
    monkeypatch.setenv("GREETING", "Hello from test")

    importlib.reload(hello_app)

    client = hello_app.app.test_client()
    response = client.get("/")

    assert response.status_code == 200
    assert b"Hello from test" in response.data
    assert b"Visits: 1" in response.data

    visits_file = tmp_path / "visits.txt"
    assert visits_file.read_text() == "1"
