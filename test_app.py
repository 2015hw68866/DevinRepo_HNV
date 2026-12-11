import pytest

import app as app_module


@pytest.fixture
def client(tmp_path, monkeypatch):
    monkeypatch.setattr(app_module, "DATABASE", str(tmp_path / "test.db"))
    app_module.init_db()
    app_module.app.config["TESTING"] = True
    with app_module.app.test_client() as client:
        yield client


def login(client, username, password):
    return client.post(
        "/login",
        data={"username": username, "password": password},
        follow_redirects=False,
    )


def register(client, username, password):
    return client.post(
        "/register",
        data={"username": username, "password": password},
        follow_redirects=False,
    )


def test_login_page_loads(client):
    resp = client.get("/login")
    assert resp.status_code == 200
    assert b"Log in" in resp.data


def test_register_page_loads(client):
    resp = client.get("/register")
    assert resp.status_code == 200
    assert b"Create account" in resp.data


def test_home_redirects_when_logged_out(client):
    resp = client.get("/")
    assert resp.status_code == 302
    assert "/login" in resp.headers["Location"]


def test_valid_login_redirects_to_home(client):
    resp = login(client, "admin", "admin123")
    assert resp.status_code == 302
    assert resp.headers["Location"] == "/"

    resp = client.get("/")
    assert resp.status_code == 200
    assert b"Welcome, admin!" in resp.data


def test_invalid_login_shows_error(client):
    resp = login(client, "admin", "wrongpassword")
    assert resp.status_code == 200
    assert b"Invalid username or password" in resp.data


def test_register_then_login(client):
    resp = register(client, "newuser", "pass123")
    assert resp.status_code == 302
    assert "/login" in resp.headers["Location"]

    resp = login(client, "newuser", "pass123")
    assert resp.status_code == 302
    assert resp.headers["Location"] == "/"


def test_register_duplicate_username_fails(client):
    resp = register(client, "admin", "otherpass")
    assert resp.status_code == 200
    assert b"already taken" in resp.data


def test_register_empty_fields_fails(client):
    resp = register(client, "", "")
    assert resp.status_code == 200
    assert b"required" in resp.data


@pytest.mark.parametrize("page", ["/sales", "/service", "/admin"])
def test_pages_require_login(client, page):
    resp = client.get(page)
    assert resp.status_code == 302
    assert "/login" in resp.headers["Location"]


@pytest.mark.parametrize("page", ["/sales", "/service"])
def test_pages_load_when_logged_in(client, page):
    login(client, "admin", "admin123")
    assert client.get(page).status_code == 200


def test_nav_menu_present_on_home(client):
    login(client, "admin", "admin123")
    resp = client.get("/")
    for label in (b"Home", b"Sales", b"Service", b"Admin", b"Log out"):
        assert label in resp.data


def test_admin_page_lists_users_for_admin(client):
    login(client, "admin", "admin123")
    resp = client.get("/admin")
    assert resp.status_code == 200
    assert b"admin" in resp.data


def test_admin_page_blocked_for_regular_user(client):
    register(client, "regular", "pass123")
    login(client, "regular", "pass123")
    resp = client.get("/admin")
    assert resp.status_code == 302
    assert resp.headers["Location"] == "/"


def test_logout_clears_session(client):
    login(client, "admin", "admin123")
    client.get("/logout")
    resp = client.get("/")
    assert resp.status_code == 302
    assert "/login" in resp.headers["Location"]
