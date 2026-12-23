from flask import Flask, render_template, request, jsonify
from keras.models import load_model
import numpy as np
import cv2
import os

app = Flask(__name__)
app.config['MAX_CONTENT_LENGTH'] = 10 * 1024 * 1024

MODEL_PATH = os.path.join(app.root_path, 'models', 'spine_deformity_cnn_model_11_1.keras')
model = None
model_error = None

try:
    model = load_model(MODEL_PATH)
except Exception as error:
    model_error = str(error)

ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'bmp', 'webp'}


def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    if 'file' not in request.files:
        return jsonify({'error': 'Please choose an X-ray image.'}), 400

    file = request.files['file']

    if file.filename == '':
        return jsonify({'error': 'Please choose an X-ray image.'}), 400

    if not allowed_file(file.filename):
        return jsonify({'error': 'Unsupported file type. Use JPG, PNG, BMP, or WEBP.'}), 400

    if model is None:
        return jsonify({
            'error': 'The analysis model is unavailable. Please restart the app after updating the model runtime.'
        }), 503

    img = cv2.imdecode(np.frombuffer(file.read(), np.uint8), cv2.IMREAD_GRAYSCALE)
    if img is None:
        return jsonify({'error': 'We could not read that image. Please try another file.'}), 400

    img = cv2.resize(img, (224, 224))

    img = img/255.0
    img = np.expand_dims(img, 0)

    prediction = float(model.predict(img, verbose=0)[0][0])
    deformity_detected = prediction > 0.5
    confidence = prediction if deformity_detected else 1 - prediction
    result = 'Spine Deformity detected' if deformity_detected else 'No Spine Deformity detected'

    return jsonify({
        'result': result,
        'detected': deformity_detected,
        'confidence': round(confidence * 100, 1)
    })


@app.errorhandler(413)
def file_too_large(_error):
    return jsonify({'error': 'The selected image is too large. Maximum size is 10 MB.'}), 413

if __name__ == '__main__':
    app.run(debug=False)
