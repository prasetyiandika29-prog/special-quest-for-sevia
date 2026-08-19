from flask import Flask, render_template_string, jsonify, request
from flask_mail import Mail, Message

app = Flask(__name__)

# Konfigurasi Pengiriman Email
app.config['MAIL_SERVER'] = 'smtp.gmail.com'
app.config['MAIL_PORT'] = 587
app.config['MAIL_USE_TLS'] = True
app.config['MAIL_USERNAME'] = 'prasetyiandika29@gmail.com'
app.config['MAIL_PASSWORD'] = 'mmmyfgpmssxqcghl'      # Ganti dengan 16 digit App Password
app.config['MAIL_DEFAULT_SENDER'] = 'prasetyiandika29@gmail.com'

mail = Mail(app)

HTML_TEMPLATE = """
<!DOCTYPE html>
<html lang="id">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=1.0, user-scalable=no">
    <title>For Sevia ❤️</title>
    <style>
        * {
            box-sizing: border-box;
            -webkit-tap-highlight-color: transparent;
        }
        body {
            margin: 0;
            padding: 20px;
            display: flex;
            justify-content: center;
            align-items: center;
            min-height: 100vh;
            background: linear-gradient(135deg, #ff9a9e 0%, #fecfef 99%, #feada6 100%);
            font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
            overflow: hidden;
        }
        .card {
            background: rgba(255, 255, 255, 0.92);
            backdrop-filter: blur(10px);
            padding: 30px 20px;
            border-radius: 25px;
            box-shadow: 0 15px 35px rgba(216, 27, 96, 0.2);
            text-align: center;
            width: 100%;
            max-width: 350px;
            position: relative;
        }
        .emoji {
            font-size: 50px;
            margin-bottom: 10px;
        }
        h1 {
            color: #d81b60;
            font-size: 22px;
            margin: 10px 0 25px 0;
            line-height: 1.4;
        }
        .btn-container {
            display: flex;
            justify-content: center;
            align-items: center;
            gap: 15px;
            min-height: 60px;
            position: relative;
        }
        button {
            padding: 14px 28px;
            font-size: 16px;
            border: none;
            border-radius: 50px;
            font-weight: bold;
            cursor: pointer;
            box-shadow: 0 4px 10px rgba(0,0,0,0.1);
        }
        #yesBtn {
            background: linear-gradient(45deg, #ff4081, #ff80ab);
            color: white;
            width: 120px;
        }
        #noBtn {
            background-color: #eee;
            color: #555;
            width: 100px;
            position: absolute;
            transition: all 0.2s ease;
        }
        #successMessage {
            display: none;
        }
        #successMessage h2 {
            color: #d81b60;
            font-size: 24px;
            margin-bottom: 10px;
        }
        #successMessage p {
            color: #555;
            font-size: 16px;
        }
    </style>
</head>
<body>

    <div class="card">
        <div id="questionContainer">
            <div class="emoji">🌹</div>
            <h1>Sevia, will you be my girlfriend?</h1>
            <div class="btn-container">
                <button id="yesBtn" onclick="selectAnswer('YES')">YES! 💖</button>
                <button id="noBtn" ontouchstart="moveNoButton()" onclick="moveNoButton()">No 💔</button>
            </div>
        </div>

        <div id="successMessage">
            <div class="emoji">🥰✨</div>
            <h2>Yay! I Love You! ❤️</h2>
            <p>Kamu udah bikin hari ini jadi hari paling spesial!</p>
        </div>
    </div>

    <script>
        // Mengatur urutan posisi awal tombol No
        window.onload = function() {
            const noBtn = document.getElementById('noBtn');
            noBtn.style.right = '20px';
        };

        // Fungsi agar tombol 'No' berpindah posisi saat disentuh/ditap di HP
        function moveNoButton() {
            const noBtn = document.getElementById('noBtn');
            const padding = 20;
            
            const maxX = window.innerWidth - noBtn.offsetWidth - padding;
            const maxY = window.innerHeight - noBtn.offsetHeight - padding;

            const randomX = Math.max(padding, Math.floor(Math.random() * maxX));
            const randomY = Math.max(padding, Math.floor(Math.random() * maxY));

            noBtn.style.position = 'fixed';
            noBtn.style.left = randomX + 'px';
            noBtn.style.top = randomY + 'px';
        }

        // Mengirimkan jawaban diam-diam ke server
        function selectAnswer(answer) {
            fetch('/submit', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ choice: answer })
            });

            document.getElementById('questionContainer').style.display = 'none';
            document.getElementById('successMessage').style.display = 'block';
        }
    </script>
</body>
</html>
"""

@app.route('/')
def home():
    return render_template_string(HTML_TEMPLATE)

@app.route('/submit', methods=['POST'])
def submit():
    data = request.get_json()
    user_choice = data.get('choice', 'UNKNOWN')
    
    try:
        msg = Message(
            subject=f"Jawaban dari Sevia: {user_choice}",
            recipients=['prasetyiandika29@gmail.com'],
            body=f"Sevia baru saja memilih opsi: {user_choice} di web!"
        )
        mail.send(msg)
    except Exception as e:
        print(f"Error kirim email: {e}")

    return jsonify({"status": "success"})

if __name__ == '__main__':
    # host='0.0.0.0' agar bisa diakses dari HP lewat koneksi Wi-Fi yang sama
    app.run(host='0.0.0.0', port=5000, debug=True)
