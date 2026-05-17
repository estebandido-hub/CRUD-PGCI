from flask import Flask


# =====================================================
# CREAR APP FLASK
# =====================================================

app = Flask(__name__)


# =====================================================
# RUTA PRINCIPAL
# =====================================================

@app.route("/")

def inicio():

    return {
        "mensaje": "Servidor Flask funcionando correctamente"
    }


# =====================================================
# RUTA MATEMÁTICAS
# =====================================================

@app.route("/matematicas/nivel_1")

def matematicas_nivel_1():

    preguntas = [

        {
            "pregunta": "¿Cuánto es 5 + 3?",
            "respuesta": "8"
        },

        {
            "pregunta": "¿Cuánto es 10 - 4?",
            "respuesta": "6"
        },

        {
            "pregunta": "¿Cuánto es 2 x 3?",
            "respuesta": "6"
        }
    ]

    return {
        "nivel": "Nivel 1",
        "materia": "Matemáticas",
        "preguntas": preguntas
    }


@app.route("/matematicas/nivel_2")

def matematicas_nivel_2():

    preguntas = [

        {
            "pregunta": "¿Cuánto es 15 x 8?",
            "respuesta": "120"
        },

        {
            "pregunta": "¿Cuánto es 144 / 12?",
            "respuesta": "12"
        },

        {
            "pregunta": "¿Cuánto es 7²?",
            "respuesta": "49"
        }
    ]

    return {
        "nivel": "Nivel 2",
        "materia": "Matemáticas",
        "preguntas": preguntas
    }


@app.route("/matematicas/nivel_3")

def matematicas_nivel_3():

    preguntas = [

        {
            "pregunta": "¿Cuánto es la raíz cuadrada de 169?",
            "respuesta": "13"
        },

        {
            "pregunta": "Si x² = 81, ¿cuánto es x?",
            "respuesta": "9"
        },

        {
            "pregunta": "¿Cuánto es 3³ + 4²?",
            "respuesta": "43"
        }
    ]

    return {
        "nivel": "Nivel 3",
        "materia": "Matemáticas",
        "preguntas": preguntas
    }


# =====================================================
# EJECUTAR SERVIDOR
# =====================================================

if __name__ == "__main__":

    app.run(
        debug=True,
        port=5000
    )



