import pytest
import requests

BASE_URL = "https://restful-booker.herokuapp.com"


def test_get_booking():
    # Act：送請求
    r = requests.get(f"{BASE_URL}/booking/1", headers={"Accept": "application/json"})

    # Assert：狀態碼
    assert r.status_code == 200

    # Assert：欄位都在（不比對值，因為資料會被別人改）
    data = r.json()
    assert "firstname" in data
    assert "lastname" in data
    assert "checkin" in data["bookingdates"]


def test_get_booking_not_found():

    r = requests.get(f"{BASE_URL}/booking/999999", headers={"Accept": "application/json"})

    assert r.status_code == 404


def test_create_booking():
    booking_data = {
        "firstname": "Test",
        "lastname": "User",
        "totalprice": 100,
        "depositpaid": True,
        "bookingdates": {
            "checkin": "2026-12-20",
            "checkout": "2026-12-25"
        }
    }

    r = requests.post(f"{BASE_URL}/booking", headers={"Accept": "application/json"}, json=booking_data)

    assert r.status_code == 200

    data = r.json()
    
    assert data["booking"]["firstname"] == "Test"
    assert data["booking"]["lastname"] == "User"
    assert data["booking"]["totalprice"] == 100
    assert data["booking"]["depositpaid"] == True
    assert data["booking"]["bookingdates"] == {
            "checkin": "2026-12-20",
            "checkout": "2026-12-25"
        }
    assert "bookingid" in data


@pytest.mark.xfail(reason="Bug: 退房早於入住仍可建立，系統應回 400")
def test_create_wrong_date():
    booking_data = {
        "firstname": "Test",
        "lastname": "User",
        "totalprice": 100,
        "depositpaid": True,
        "bookingdates": {
            "checkin": "2026-12-31",
            "checkout": "2026-12-30"
        }
    }

    r = requests.post(f"{BASE_URL}/booking", headers={"Accept": "application/json"}, json=booking_data)

    assert r.status_code == 400


def test_auth_success():
    accounts_info = {
        "username": "admin",
        "password": "password123"
    }

    r = requests.post(f"{BASE_URL}/auth", headers={"Accept": "application/json"}, json=accounts_info)

    assert r.status_code == 200

    assert "token" in r.json()


@pytest.mark.xfail(reason="Bug: 登入資訊有誤卻回200,僅能從response文字判斷錯誤")
def test_auth_fail():
    accounts_info = {
        "username": "admin",
        "password": "wrongpasssss"
    }

    r = requests.post(f"{BASE_URL}/auth", headers={"Accept": "application/json"}, json=accounts_info)

    assert r.status_code in (401,403)
    assert "token" not in r.json()