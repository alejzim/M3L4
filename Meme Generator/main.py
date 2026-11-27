# Importar Flask y las funciones necesarias
from flask import Flask, render_template, request, send_from_directory

app = Flask(__name__)


@app.route('/', methods=['GET', 'POST'])
def index():
    # Valores iniciales para mostrar la página por primera vez
    selected_image = 'logo.svg'
    text_top = ''
    text_bottom = ''
    text_top_y = 10
    text_bottom_y = 10
    selected_color = 'white'

    if request.method == 'POST':
        selected_image = request.form.get('image-selector', 'logo.svg')
        text_top = request.form.get('textTop', '')
        text_bottom = request.form.get('textBottom', '')
        selected_color = request.form.get('color-selector', 'white')

        # Si la posición no es un número, se usa el valor inicial
        try:
            text_top_y = int(request.form.get('textTop_y', 10))
        except ValueError:
            text_top_y = 10
        try:
            text_bottom_y = int(request.form.get('textBottom_y', 10))
        except ValueError:
            text_bottom_y = 10

        # Mantener las posiciones dentro de la imagen
        text_top_y = max(0, min(100, text_top_y))
        text_bottom_y = max(0, min(100, text_bottom_y))

    return render_template(
        'index.html',
        selected_image=selected_image,
        text_top=text_top,
        text_bottom=text_bottom,
        text_top_y=text_top_y,
        text_bottom_y=text_bottom_y,
        selected_color=selected_color,
    )


@app.route('/static/img/<path:path>')
def serve_images(path):
    return send_from_directory('static/img', path)


if __name__ == '__main__':
    app.run(debug=True)
