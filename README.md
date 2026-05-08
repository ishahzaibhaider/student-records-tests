# Student Records — Selenium Test Suite

Automated browser tests for the Student Records web application
(`https://github.com/ishahzaibhaider/DevOppsAssign2`), written in Python with
`selenium` + `pytest`. Designed to run inside Docker against a headless
Chrome instance so they execute identically locally and inside the Jenkins
pipeline on AWS EC2.

## Test inventory (23 tests)

| File | Tests |
|------|-------|
| `tests/test_health.py` | 2 — `/health` returns 200 + JSON `{status: "ok"}` |
| `tests/test_homepage.py` | 4 — page load, header, Add button, navigation |
| `tests/test_add_form.py` | 5 — form fields present + Cancel works |
| `tests/test_validation.py` | 3 — HTML5 required / min / max validation |
| `tests/test_create_student.py` | 4 — happy-path create, success banner, row visibility, duplicate-roll error |
| `tests/test_grade_calculation.py` | 3 — A+ / B / F grade rendering |
| `tests/test_delete_student.py` | 2 — delete row + confirmation message |

## How tests reach the app (Docker network design)

The Jenkins pipeline uses a two-container test setup, joined onto the
**same Docker network** as the running app container:

```
┌───────────────────────────────────────────────────────────┐
│ docker-compose-jenkins.yml (the deployed app)             │
│   student_records_web_ci  (port 3000, internal)           │
│   student_records_mongo_ci                                │
└───────────────────────────────────────────────────────────┘
                          ▲
                          │  http://student_records_web_ci:3000
                          │
┌───────────────────────────────────────────────────────────┐
│ Test stage (started by Jenkinsfile, on the same network)  │
│   selenium/standalone-chrome  (port 4444)                 │
│        ▲                                                   │
│        │ webdriver.Remote                                  │
│        │                                                   │
│   python:3.11-slim  ←  /tests bind-mount  ←  Jenkins WS   │
│        $ pytest --junitxml=results.xml                     │
└───────────────────────────────────────────────────────────┘
```

Two env vars are read by `conftest.py`:

| Variable | Default | Set by |
|---|---|---|
| `APP_URL` | `http://localhost:3000` | Jenkinsfile → `http://student_records_web_ci:3000` |
| `SELENIUM_URL` | `http://localhost:4444/wd/hub` | Jenkinsfile → `http://selenium-chrome:4444/wd/hub` |

## Running locally

```bash
# Start the app first (in the DevOppsAssign2 repo):
docker-compose -f docker-compose-jenkins.yml up -d

# Start a Selenium Chrome node:
docker run -d --rm --name selenium-chrome \
  -p 4444:4444 --shm-size=2g selenium/standalone-chrome

# Run the tests:
pip install -r requirements.txt
APP_URL=http://localhost:3001 SELENIUM_URL=http://localhost:4444/wd/hub pytest
```

## Design decisions

* **Headless Chrome via remote webdriver** rather than installing Chrome+chromedriver
  in a custom image — keeps the test image small and uses Selenium's
  recommended split between test runner and browser node.
* **Unique roll numbers per test** (`unique_roll` fixture using `uuid4`) so tests
  don't depend on DB cleanup between runs and can run against a long-lived DB.
* **Function-scoped driver fixture** so each test gets a fresh browser session.
