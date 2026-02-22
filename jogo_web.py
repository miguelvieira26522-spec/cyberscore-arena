from flask import Flask, render_template, request, session
import random

app = Flask(__name__)
app.secret_key = "segredo_super_secreto"

@app.route("/", methods=["GET", "POST"])
def index():
    if "numero" not in session:
        session["numero"] = random.randint(1, 100)
        session["tentativas"] = 0

    mensagem = ""

    if request.method == "POST":
        chute = int(request.form["chute"])
        session["tentativas"] += 1

        if chute < session["numero"]:
            mensagem = "📉 O número é MAIOR!"
        elif chute > session["numero"]:
            mensagem = "📈 O número é MENOR!"
        else:
            mensagem = f"🎉 Você acertou em {session['tentativas']} tentativas!"
            session.pop("numero")
            session.pop("tentativas")

    return render_template("index.html", mensagem=mensagem)

if __name__ == "__main__":
    app.run(debug=True)
