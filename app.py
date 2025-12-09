from flask import Flask, render_template, request, send_file, url_for, redirect
from rembg import remove
from PIL import Image
import os
import io
import uuid

app = Flask(__name__)

UPLOAD_FOLDER = 'static/results'
if not os.path.exists(UPLOAD_FOLDER):
    os.makedirs(UPLOAD_FOLDER)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/remove', methods=['POST'])
def remove_bg():
    if 'image' not in request.files:
        return 'No file uploaded', 400

    file = request.files['image']
    input_img = Image.open(file).convert("RGBA")

    # Remove background
    output_img = remove(input_img)

    # Save result to static folder
    filename = str(uuid.uuid4()) + '.png'
    save_path = os.path.join(UPLOAD_FOLDER, filename)
    output_img.save(save_path)

    return render_template('result.html', filename=filename)

@app.route('/download/<filename>')
def download(filename):
    return send_file(os.path.join(UPLOAD_FOLDER, filename), as_attachment=True)

if __name__ == '__main__':
    app.run(debug=True)
