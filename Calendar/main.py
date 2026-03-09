from flask import Flask, render_template, send_from_directory
import os


app = Flask(__name__)

# Маршрут для главной страницы
@app.route('/')
def index():
    return render_template('index.html')

# Запуск сервера
if __name__ == '__main__':
    # Убедитесь, что папка templates существует и index.html там
    app.run(debug=True, port=5000)