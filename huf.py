from flask import Flask, render_template_string

app = Flask(__name__)

# HTML shabloni
html_template = """
<!DOCTYPE html>
<html>
<head>
    <title>Localhost Server</title>
    <style>
        body {
            font-family: Arial, sans-serif;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            display: flex;
            justify-content: center;
            align-items: center;
            height: 100vh;
            margin: 0;
        }
        .container {
            background: white;
            padding: 40px;
            border-radius: 10px;
            box-shadow: 0 10px 25px rgba(0, 0, 0, 0.2);
            text-align: center;
            max-width: 500px;
        }
        h1 {
            color: #667eea;
            margin-bottom: 20px;
        }
        p {
            color: #333;
            font-size: 16px;
            line-height: 1.6;
        }
        .button {
            display: inline-block;
            margin-top: 20px;
            padding: 10px 20px;
            background-color: #667eea;
            color: white;
            text-decoration: none;
            border-radius: 5px;
            cursor: pointer;
        }
        .button:hover {
            background-color: #764ba2;
        }
    </style>
</head>
<body>
    <div class="container">
        <h1>🚀 Localhost Server</h1>
        <p>Salom! Bu server localhost da ishlayapti.</p>
        <p>Manzil: <strong>{{ url }}</strong></p>
        <a href="/salom" class="button">Salomlashing</a>
    </div>
</body>
</html>
"""

@app.route('/')
def home():
    return render_template_string(html_template, url="http://localhost:5000")

@app.route('/salom')
def salom():
    return """
    <!DOCTYPE html>
    <html>
    <head>
        <title>Salomlashish</title>
        <style>
            body {
                font-family: Arial;
                background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
                display: flex;
                justify-content: center;
                align-items: center;
                height: 100vh;
                margin: 0;
            }
            .container {
                background: white;
                padding: 40px;
                border-radius: 10px;
                box-shadow: 0 10px 25px rgba(0, 0, 0, 0.2);
                text-align: center;
            }
            h1 { color: #667eea; }
            a { 
                display: inline-block;
                margin-top: 20px;
                padding: 10px 20px;
                background-color: #667eea;
                color: white;
                text-decoration: none;
                border-radius: 5px;
            }
        </style>
    </head>
    <body>
        <div class="container">
            <h1>👋 Assalom alaikum!</h1>
            <p>Localhost serveri muvaffaqiyatli ishlayapti!</p>
            <a href="/">Orqaga qaytish</a>
        </div>
    </body>
    </html>
    """

if __name__ == '__main__':
    print("=" * 50)
    print("🌐 Localhost Server ishga tushdi!")
    print("=" * 50)
    print("📍 Manzil: http://localhost:5000")
    print("📍 Salomlashish: http://localhost:5000/salom")
    print("=" * 50)
    print("⌨️  Serverни to'xtatish uchun: CTRL + C")
    print("=" * 50)
    
    app.run(debug=True, host='localhost', port=5000)
