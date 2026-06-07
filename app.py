from flask import Flask, request, jsonify
from urllib.parse import unquote
import os

app = Flask(__name__)

DANGEROUS_PATTERNS = [
    "../", "..\\", "/etc/passwd", "/etc/shadow",
    "%2e%2e%2f", "%252e%252e%252f", "%00"
]

def is_dangerous(url_param):
    if not url_param:
        return False
    decoded_once = unquote(url_param)
    decoded_twice = unquote(decoded_once)
    test_strings = [url_param.lower(), decoded_once.lower(), decoded_twice.lower()]
    for test_str in test_strings:
        for pattern in DANGEROUS_PATTERNS:
            if pattern.lower() in test_str:
                return True
    return False

@app.route('/check', methods=['GET'])
def check_url():
    file_param = request.args.get('file', '')
    blocked = is_dangerous(file_param)
    return jsonify({
        'url': file_param,
        'blocked': blocked,
        'message': 'Blocked: Path Traversal detected' if blocked else 'Passed: URL is safe'
    })

@app.route('/health', methods=['GET'])
def health():
    return jsonify({'status': 'ok', 'version': '1.0'})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)