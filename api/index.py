from flask import Flask, jsonify, request
import requests
import random
import string

app = Flask(__name__)

API_URL = "https://www.1secmail.com/api/v1/"
CREDIT = "Powered by AMMAR"

def generate_random_user():
    return ''.join(random.choices(string.ascii_lowercase + string.digits, k=10))

@app.route('/')
def home():
    return jsonify({
        "status": "active",
        "message": "Temp Mail API is running!",
        "credit": CREDIT
    })

# 1. Generate Random Email
@app.route('/gen')
def gen_email():
    user = generate_random_user()
    domain = "1secmail.com"
    return jsonify({
        "email": f"{user}@{domain}",
        "login": user,
        "domain": domain,
        "credit": CREDIT
    })

# 2. Check Messages
@app.route('/msgs')
def check_messages():
    login = request.args.get('login')
    domain = request.args.get('domain')
    
    if not login or not domain:
        return jsonify({"error": "Missing parameters", "credit": CREDIT}), 400
        
    response = requests.get(f"{API_URL}?action=getMessages&login={login}&domain={domain}")
    emails = response.json()
    
    return jsonify({
        "messages": emails,
        "count": len(emails),
        "credit": CREDIT
    })

if __name__ == "__main__":
    app.run(debug=True)
