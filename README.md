# Restful Booker API Test

API tests for [Restful Booker](https://restful-booker.herokuapp.com), a practice booking API for learning API testing.

Tests cover the full CRUD cycle (Create, Read, Update, Delete) plus authentication, using pytest and requests.

## Test cases

| Test | What it checks |
|---|---|
| `test_get_booking` | Create a booking, then GET it — all fields match |
| `test_get_booking_not_found` | GET a non-existent booking — returns 404 |
| `test_create_booking` | POST a new booking — response contains the sent data and a booking ID |
| `test_create_wrong_date` | POST with checkout before checkin — should return 400 *(xfail: returns 200)* |
| `test_auth_success` | POST valid credentials — returns a token |
| `test_auth_fail` | POST wrong password — should return 401 *(xfail: returns 200)* |
| `test_update_booking` | Create, then PUT with new data — response reflects the update |
| `test_del_booking` | Create, DELETE, then GET again — returns 404 |

### Bugs found

Tests marked `xfail` document issues in the API:

- **Checkout before checkin accepted**: `POST /booking` with `checkout` earlier than `checkin` returns 200 and creates the booking. Expected: 400.
- **Wrong password returns 200**: `POST /auth` with incorrect credentials returns 200 with `{"reason":"Bad credentials"}` instead of 401.

## Prerequisites

- Python 3.13+
- pip

## Setup

```bash
git clone https://github.com/AlienYukii/restful-booker-API-test.git
cd restful-booker-API-test
python -m venv venv
venv\Scripts\activate        # Windows
# source venv/bin/activate   # macOS / Linux
pip install -r requirements.txt
```

## Run tests

```bash
python -m pytest -v
```

## CI

GitHub Actions runs `python -m pytest -v` on every push and pull request.

> **Note**: Tests hit the live Restful Booker server. If the server is slow or down, CI may fail even though the tests are correct. Each test creates its own data to avoid depending on shared bookings that other users may delete.

## Tech stack

- Python 3.13
- pytest 9.2
- requests 2.34
