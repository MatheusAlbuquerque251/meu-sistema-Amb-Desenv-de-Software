import time
import psycopg2
from flask import Flask

app = Flask(__name__)

def conectar():
    for _ in range(10):  # espera o banco subir
        try:
            return psycopg2.connect(host="db", dbname="visitas",
                                    user="postgres", password="senha123")
        except psycopg2.OperationalError:
            time.sleep(2)
    raise RuntimeError("Sem conexão com o banco")

def iniciar_tabela():
    conn = conectar()
    cur = conn.cursor()
    cur.execute("CREATE TABLE IF NOT EXISTS contador (id INT PRIMARY KEY, total INT)")
    cur.execute("INSERT INTO contador VALUES (1, 0) ON CONFLICT DO NOTHING")
    conn.commit(); cur.close(); conn.close()

@app.route("/")
def home():
    return "Olá do container!"

@app.route("/visitas")
def visitas():
    conn = conectar()
    cur = conn.cursor()
    cur.execute("UPDATE contador SET total = total + 1 WHERE id = 1 RETURNING total")
    total = cur.fetchone()[0]
    conn.commit(); cur.close(); conn.close()
    return f"Visitas: {total}"

if __name__ == "__main__":
    iniciar_tabela()
    app.run(host="0.0.0.0", port=5000)
