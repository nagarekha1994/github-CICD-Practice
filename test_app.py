from app import welcome

def test_welcome():
    assert welcome() == "Hello! My second CI/CD pipeline."
