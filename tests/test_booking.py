import pytest
import requests

BASE_URL = "https://restful-booker.herokuapp.com"


def test_get_booking():
    # Arrange：自己新增，避免依賴公開資料被別人刪除導致 flaky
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
    create_r = requests.post(f"{BASE_URL}/booking", headers={"Accept": "application/json"}, json=booking_data)
    booking_id = create_r.json()["bookingid"]

    # Act：查那筆
    r = requests.get(f"{BASE_URL}/booking/{booking_id}", headers={"Accept": "application/json"})

    # Assert
    assert r.status_code == 200
    data = r.json()
    assert data["firstname"] == "Test"
    assert data["lastname"] == "User"
    assert data["totalprice"] == 100
    assert data["depositpaid"] == True
    assert data["bookingdates"] == {
            "checkin": "2026-12-20",
            "checkout": "2026-12-25"
        }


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

def test_update_booking():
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

    booking_r = requests.post(f"{BASE_URL}/booking", headers={"Accept": "application/json"}, json=booking_data)

    assert booking_r.status_code == 200
    
    data = booking_r.json()
    
    assert "bookingid" in data

    id = data["bookingid"]

    updated_data = {
        "firstname": "New",
        "lastname": "Man",
        "totalprice": 500,
        "depositpaid": False,
        "bookingdates": {
            "checkin": "2027-01-01",
            "checkout": "2027-01-05"
        }
    }

    update_r = requests.put(f"{BASE_URL}/booking/{id}", json=updated_data, auth=("admin", "password123"))

    assert update_r.status_code == 200

    update_data = update_r.json()

    assert update_data["firstname"] == "New"
    assert update_data["lastname"] == "Man"
    assert update_data["totalprice"] == 500
    assert update_data["depositpaid"] == False
    assert update_data["bookingdates"] == {
            "checkin": "2027-01-01",
            "checkout": "2027-01-05"
        }

def test_del_booking():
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

    booking_r = requests.post(f"{BASE_URL}/booking", headers={"Accept": "application/json"}, json=booking_data)

    assert booking_r.status_code == 200
    
    data = booking_r.json()
    
    assert "bookingid" in data

    id = data["bookingid"]

    del_r = requests.delete(f"{BASE_URL}/booking/{id}", auth=("admin", "password123"))

    assert del_r.status_code == 201

    re_get_r = requests.get(f"{BASE_URL}/booking/{id}", headers={"Accept": "application/json"})

    assert re_get_r.status_code == 404