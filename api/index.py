from flask import Flask, jsonify, request, render_template_string
from flask_cors import CORS
import requests
import random
import string

app = Flask(__name__)
CORS(app)

API_URL = "https://www.1secmail.com/api/v1/"
CREDIT = "Powered by AMMAR H4CK3R"

# --- HTML TEMPLATE (Directly inside Python) ---
HTML_PAGE = '''
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Temp Mail - AMMAR</title>
    <script src="https://cdn.tailwindcss.com"></script>
    <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.0.0/css/all.min.css">
</head>
<body class="bg-gray-900 text-white min-h-screen flex items-center justify-center p-4">
    <div class="w-full max-w-2xl bg-gray-800 rounded-2xl shadow-2xl p-6 border border-gray-700">
        <h1 class="text-3xl font-bold text-center mb-6 text-blue-400">Temp Mail AMMAR</h1>
        
        <div class="flex flex-col md:flex-row gap-2 mb-6">
            <input type="text" id="email-box" readonly class="flex-1 bg-gray-700 border border-gray-600 rounded-lg p-3 text-center outline-none">
            <button onclick="copyEmail()" class="bg-blue-600 px-6 py-3 rounded-lg font-bold">Copy</button>
            <button onclick="location.reload()" class="bg-green-600 px-4 py-3 rounded-lg"><i class="fas fa-sync"></i></button>
        </div>

        <div class="mt-8">
            <h2 class="text-xl font-semibold mb-4">Inbox</h2>
            <div id="inbox-list" class="space-y-3">
                <p class="text-gray-500 text-center py-5">Checking for messages...</p>
            </div>
        </div>
        
        <div class="mt-10 pt-4 border-t border-gray-700 text-center text-gray-500 italic">
            {{ credit }}
        </div>
    </div>

    <script>
        let login = "";
        let domain = "";

        async function init() {
            try {
                const res = await fetch('/gen');
                const data = await res.json();
                login = data.login;
                domain = data.domain;
                document.getElementById('email-box').value = data.email;
                setInterval(checkMsgs, 5000); // Check every 5 seconds
            } catch(e) { document.getElementById('email-box').value = "Error Loading API"; }
        }

        async function checkMsgs() {
            if(!login) return;
            const res = await fetch(`/msgs?login=${login}&domain=${domain}`);
            const data = await res.json();
            const list = document.getElementById('inbox-list');
            if(data.messages.length > 0) {
                list.innerHTML = "";
                data.messages.forEach(m => {
                    list.innerHTML += `<div class="bg-gray-700 p-3 rounded border-l-4 border-blue-500">
                        <b>From:</b> ${m.from}<br><b>Subject:</b> ${m.subject}</div>`;
                });
            }
        }

        function copyEmail() {
            const box = document.getElementById('email-box');
            box.select();
            document.execCommand('copy');
            alert("Copied!");
        }
        window.onload = init;
    </script>
</body>
</html>
'''

# --- API ENDPOINTS ---

@app.route('/')
def index():
    return render_template_string(HTML_PAGE, credit=CREDIT)

@app.route('/gen')
def gen_email():
    user = ''.join(random.choices(string.ascii_lowercase + string.digits, k=10))
    return jsonify({"email": f"{user}@1secmail.com", "login": user, "domain": "1secmail.com", "credit": CREDIT})

@app.route('/msgs')
def check_messages():
    l = request.args.get('login')
    d = request.args.get('domain')
    r = requests.get(f"{API_URL}?action=getMessages&login={l}&domain={d}")
    return jsonify({"messages": r.json(), "credit": CREDIT})
