from flask import Flask, render_template, request, jsonify
from keras.models import load_model
import numpy as np
import cv2

app = Flask(__name__)
model = load_model('models/spine_deformity_cnn_model_11.keras')

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    if 'file' not in request.files:
        return jsonify({'error': 'No file part'})

    file = request.files['file']

    if file.filename == '':
        return jsonify({'error': 'No selected file'})

    img = cv2.imdecode(np.frombuffer(file.read(), np.uint8), cv2.IMREAD_GRAYSCALE)
    img = cv2.resize(img, (224, 224))
    # img = img.astype('float32') / 255.0
    # img = np.expand_dims(img, axis=-1)
    img = np.expand_dims(img/255.0, 0)

    prediction = model.predict(img)
    result = 'Spine Deformity detected' if prediction[0][0] > 0.5 else 'No Spine Deformity is detected'
    print(result)

    return jsonify({'result': result})

if __name__ == '__main__':
    app.run(debug=False)
