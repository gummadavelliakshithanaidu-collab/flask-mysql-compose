from flask import Flask
import mysql.connector

app = Flask(__name__)

@app.route('/')
def home():
    return "<h1>Flask App is Running with Docker Compose</h1>"

@app.route('/db')
def db_check():
    try:
        connection = mysql.connector.connect(
            host="db",
            user="root",
            password="root123",
            database="devopsdb"
        )

        cursor = connection.cursor()
        cursor.execute("SELECT 'Connected to MySQL successfully!'")
        result = cursor.fetchone()

        cursor.close()
        connection.close()

        return f"<h1>{result[0]}</h1>"

    except Exception as e:
        return f"<h1>Database connection failed</h1><p>{e}</p>"

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
