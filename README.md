#DESCARGAR PYTHON
https://www.python.org/downloads/

#CREAR UN ENTORNO VIRTUAL DE PYTHON CON EL COMANDO
py -m venv .venv

#UNA VEZ CREADO EL ENTORNO VIRTUAL VERAS LA CARPETA .venv

#INSTALA FLASK
pip install Flask

#CREAR EL ARCHIVO INICIAL DE LA APLICACION (app.py) Y COMIENZA A ESCRIBIR TU APLICACION
from flask import Flask

app = Flask(__name__)

@app.route('/')
def hello_world():
    return '¡Hola, Mundo desde Flask!'

if __name__ == '__main__':
    app.run(debug=True)


#LOAD .venv
.venv\Scripts\Activate.ps1

#EJECUTAR EL SERVIDOR DE FLASK
flask --app app run

