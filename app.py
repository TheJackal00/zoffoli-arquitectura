import os

from flask import Flask, flash, redirect, render_template, request, session, jsonify

app = Flask(__name__)

# Configuración de la aplicación
app.config["SECRET_KEY"] = "tu_clave_secreta_aqui"

@app.after_request
def after_request(response):
    """Ensure responses aren't cached"""
    response.headers["Cache-Control"] = "no-cache, no-store, must-revalidate"
    response.headers["Expires"] = 0
    response.headers["Pragma"] = "no-cache"
    return response


@app.route("/")
def index():
    return render_template("index.html")

@app.route("/servicios")
def servicios():
    return render_template("servicios.html")

@app.route("/nosotros")
def nosotros():
    return render_template("nosotros.html")

@app.route("/proyectos")
def proyectos():
    return render_template("proyectos.html")

@app.route("/contacto")
def contacto():
    return render_template("contacto.html")

if __name__ == "__main__":
    # En producción, debug debe ser False
    app.run(debug=False, host='0.0.0.0', port=int(os.environ.get('PORT', 5000)))
