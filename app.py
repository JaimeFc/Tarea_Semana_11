from flask import Flask, render_template

app = Flask (__name__)
@app.route('/')
def index ():
    #return "HOLA MUNDO"
    return render_template('index.html', title='Inicio')

@app.route('/usuarios/<nombre>')
def usuarios(nombre):
    return f"hola, {nombre}!"

@app.route('/Servicios')
def servicios():
    return "Servicios disponibles"

if __name__ == '__main__':
    app.run(debug=True)