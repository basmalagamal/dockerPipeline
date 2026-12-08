
from flask import Flask, render_template_string

app = Flask(__name__)

@app.route('/')
def home():
    return render_template_string("""
    <!DOCTYPE html>
    <html lang="en">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>My Python App</title>

        <style>
            * {
                margin: 0;
                padding: 0;
                box-sizing: border-box;
            }

            body {
                font-family: 'Segoe UI', sans-serif;
                min-height: 100vh;
                background: linear-gradient(135deg, #1e1b3a, #493879, #8b72c9);
                display: flex;
                justify-content: center;
                align-items: center;
                color: white;
                padding: 20px;
            }

            .container {
                max-width: 650px;
                width: 100%;
                text-align: center;
                background: rgba(255, 255, 255, 0.10);
                padding: 55px 35px;
                border-radius: 25px;
                border: 1px solid rgba(255, 255, 255, 0.2);
                box-shadow: 0 20px 60px rgba(0, 0, 0, 0.25);
                backdrop-filter: blur(12px);
            }

            .icon {
                font-size: 55px;
                margin-bottom: 20px;
            }

            h1 {
                font-size: 38px;
                margin-bottom: 15px;
            }

            .description {
                color: #e1dafa;
                font-size: 16px;
                line-height: 1.7;
                margin-bottom: 30px;
            }

            .status {
                display: inline-block;
                background: rgba(100, 230, 170, 0.15);
                color: #8fffc8;
                border: 1px solid rgba(100, 230, 170, 0.4);
                padding: 10px 20px;
                border-radius: 30px;
                font-size: 14px;
                margin-bottom: 30px;
            }

            .status span {
                margin-right: 8px;
            }

            .technologies {
                display: flex;
                justify-content: center;
                flex-wrap: wrap;
                gap: 12px;
                margin-bottom: 30px;
            }

            .tech {
                background: rgba(255, 255, 255, 0.12);
                padding: 10px 17px;
                border-radius: 10px;
                font-size: 14px;
            }

            .footer {
                color: #c9bce9;
                font-size: 13px;
                margin-top: 15px;
            }

            @media (max-width: 480px) {
                h1 {
                    font-size: 29px;
                }

                .container {
                    padding: 40px 20px;
                }
            }
        </style>
    </head>

    <body>
        <div class="container">

            <div class="icon">🚀</div>

            <h1>Hello, World!</h1>

            <p class="description">
                Welcome to my Python application.
                It's alive, running, and successfully deployed!
            </p>

            <div class="status">
                <span>●</span> Application is Running
            </div>

            <div class="technologies">
                <div class="tech">🐍 Python</div>
                <div class="tech">🌶️ Flask</div>
                <div class="tech">🐳 Docker</div>
                <div class="tech">⚙️ Jenkins</div>
            </div>

            <p class="description">
                Built with Python. Containerized with Docker.
                Deployed automatically with Jenkins.
            </p>

            <div class="footer">
                My First CI/CD Pipeline Project · 2026
            </div>

        </div>
    </body>
    </html>
    """)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
