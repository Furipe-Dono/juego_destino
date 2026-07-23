import random
from flask import Flask, render_template, request, redirect, session

app = Flask(__name__)
# Clave secreta necesaria para usar session en Flask
app.secret_key = 'clave_secreta_super_segura_dojo'

# Ruta raíz: Muestra el formulario
@app.route('/')
def index():
    return render_template('index.html')

# Ruta POST: Procesa los datos y los guarda en sesión
@app.route('/enviar', methods=['POST'])
def procesar_envio():
    session['nombre'] = request.form['nombre']
    session['lugar'] = request.form['lugar']
    session['numero'] = request.form['numero']
    session['comida'] = request.form['comida']
    session['profesion'] = request.form['profesion']
    
    # BONUS DE ORO: Determina aleatoriamente si es buena o mala suerte
    session['buena_suerte'] = random.choice([True, False])
    
    return redirect('/futuro')

# Ruta GET: Muestra la predicción con los datos de sesión
@app.route('/futuro')
def mostrar_futuro():
    if 'nombre' not in session:
        return redirect('/')
        
    return render_template('futuro.html')

if __name__ == '__main__':
    app.run(debug=True)