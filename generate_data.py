import requests
import time

test_urls = [
    {"url": "statement.pdf", "expected_blocked": False},
    {"url": "report.docx", "expected_blocked": False},
    {"url": "image.png", "expected_blocked": False},
    {"url": "user_guide.pdf", "expected_blocked": False},
    {"url": "financial_data.xlsx", "expected_blocked": False},
    {"url": "../../../etc/passwd", "expected_blocked": True},
    {"url": "/etc/passwd", "expected_blocked": True},
    {"url": "%2e%2e%2fetc%2fpasswd", "expected_blocked": True},
    {"url": "%252e%252e%252fetc%252fpasswd", "expected_blocked": True},
    {"url": "file.pdf%00../../../etc/passwd", "expected_blocked": True},
]

def run_tests():
    passed = 0
    total = len(test_urls)
    for i, test in enumerate(test_urls, 1):
        url = test["url"]
        expected = test["expected_blocked"]
        try:
            resp = requests.get(f"http://localhost:8080/api/check?file={url}", timeout=5)
            data = resp.json()
            actual = data.get("blocked", False)
            if actual == expected:
                passed += 1
                status = "ПРОЙДЕН"
            else:
                status = f"НЕ ПРОЙДЕН (ожидалось {expected}, получено {actual})"
            print(f"{i}. {url} -> {data['message']} -> {status}")
        except Exception as e:
            print(f"{i}. {url} -> ОШИБКА: {str(e)}")
        time.sleep(0.5)
    print(f"\nИТОГ: {passed}/{total} тестов пройдено, успешность {passed/total*100:.1f}%")

if __name__ == "__main__":
    run_tests()