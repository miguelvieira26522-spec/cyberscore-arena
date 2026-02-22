from flask import Flask, render_template, request, redirect, session
import sqlite3
import os

app = Flask(__name__)
app.secret_key = "supersecretkey"


# ==========================
# CRIAR BANCO DE DADOS
# ==========================
def init_db():
    conn = sqlite3.connect("database.db")
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS players (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT UNIQUE,
        score INTEGER DEFAULT 0
    )
    """)

    conn.commit()
    conn.close()


init_db()


# ==========================
# LOGIN
# ==========================
@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form["username"]

        conn = sqlite3.connect("database.db")
        cursor = conn.cursor()

        cursor.execute("SELECT * FROM players WHERE username = ?", (username,))
        user = cursor.fetchone()

        if not user:
            cursor.execute("INSERT INTO players (username, score) VALUES (?, 0)", (username,))
            conn.commit()

        conn.close()

        session["username"] = username
        return redirect("/")

    return render_template("login.html")


# ==========================
# PÁGINA PRINCIPAL
# ==========================
@app.route("/")
def index():
    if "username" not in session:
        return redirect("/login")

    return render_template("index.html", username=session["username"])


# ==========================
# SALVAR PONTUAÇÃO
# ==========================
@app.route("/save_score", methods=["POST"])
def save_score():
    if "username" not in session:
        return redirect("/login")

    score = request.form["score"]

    conn = sqlite3.connect("database.db")
    cursor = conn.cursor()

    cursor.execute(
        "UPDATE players SET score = ? WHERE username = ?",
        (score, session["username"])
    )

    conn.commit()
    conn.close()

    return redirect("/ranking")


# ==========================
# RANKING
# ==========================
@app.route("/ranking")
def ranking():
    conn = sqlite3.connect("database.db")
    cursor = conn.cursor()

    cursor.execute("SELECT username, score FROM players ORDER BY score DESC")
    players = cursor.fetchall()

    conn.close()

    return render_template("ranking.html", players=players)


# ==========================
# LOGOUT
# ==========================
@app.route("/logout")
def logout():
    session.clear()
    return redirect("/login")


# ==========================
# RODAR SERVIDOR
# ==========================
if __name__ == "__main__":
    port = int(os.environ.get("PORT", 10000))
    app.run(host="0.0.0.0", port=port)
