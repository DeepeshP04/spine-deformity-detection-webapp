# SpineDetect

<div align="center">

**AI-assisted spine deformity screening from spine X-ray images**

![Python](https://img.shields.io/badge/Python-3.8-blue?logo=python&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-3.0-black?logo=flask&logoColor=white)
![TensorFlow](https://img.shields.io/badge/TensorFlow-2.13-orange?logo=tensorflow&logoColor=white)
![OpenCV](https://img.shields.io/badge/OpenCV-4.11-red?logo=opencv&logoColor=white)
![Keras](https://img.shields.io/badge/Keras-2.13-red?logo=keras&logoColor=white)

</div>

---

## Overview

**SpineDetect** is a web application that uses a Convolutional Neural Network (CNN) to analyze spine X-ray images and assist with screening for spinal deformities.

Users can upload or drag and drop an X-ray image, preview it, and receive an AI-generated assessment with a confidence score. The interface is designed to be clear, responsive, and easy to use across desktop and mobile devices.

> **Medical disclaimer:** SpineDetect is intended for educational and screening support purposes only. It does not provide a medical diagnosis. Always consult a qualified healthcare professional for medical advice.

---

## Key Features

- **X-ray upload** through file selection or drag-and-drop
- **Live image preview** before analysis
- **CNN-based classification** for deformity screening
- **Confidence score** for each result
- **Clear normal and deformity result states**
- **Responsive interface** for desktop and mobile screens
- **Input validation** for file type and size
- **API error handling** for invalid or unreadable images

---

## Technology Stack

| Area | Technology |
|---|---|
| Backend | Python, Flask |
| Machine Learning | TensorFlow, Keras |
| Image Processing | OpenCV, NumPy |
| Frontend | HTML5, CSS3, JavaScript |
| Model Format | `.keras` |
| Fonts | Google Fonts — DM Sans and Manrope |

---

## Project Structure

```text
spine-deformity-detection-webapp/
├── app.py
├── requirements.txt
├── README.md
├── models/
│   ├── spine_deformity_cnn_model_11.keras
│   └── spine_deformity_cnn_model_11_1.keras
├── static/
│   ├── css/
│   │   └── style.css
│   └── images/
│       ├── deform/
│       └── normal/
├── templates/
│   └── index.html
└── venv/
```

---

## How It Works

1. The user selects or drops a spine X-ray image.
2. The browser validates and previews the selected image.
3. The image is sent to the Flask `/predict` endpoint.
4. OpenCV reads the image and converts it to grayscale.
5. The image is resized to **224 × 224** pixels and normalized.
6. The CNN model produces a probability score.
7. The application returns:
   - A normal or deformity classification
   - A model confidence percentage
   - A human-readable response

### Prediction Flow

```text
X-ray Image
    ↓
File Validation
    ↓
Grayscale Conversion
    ↓
224 × 224 Resize
    ↓
Pixel Normalization
    ↓
CNN Model
    ↓
Classification + Confidence
```

---

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/DeepeshP04/spine-deformity-detection-webapp.git
cd spine-deformity-detection-webapp
```

### 2. Create a virtual environment

**Windows**

```powershell
python -m venv venv
venv\Scripts\activate
```

**macOS/Linux**

```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

---

## Running the Application

Start the Flask development server:

```bash
python app.py
```

Open:

```text
http://127.0.0.1:5000
```

---

## Using the Application

1. Open the SpineDetect web page.
2. Upload or drag and drop a JPG, PNG, BMP, or WEBP image.
3. Review the image preview.
4. Select **Analyze X-ray**.
5. Review the screening summary and confidence score.
6. Upload another image or remove the current one to start over.

### Supported Files

- Maximum file size: **10 MB**
- Supported formats:
  - JPG / JPEG
  - PNG
  - BMP
  - WEBP

---

## API Endpoint

### `POST /predict`

Accepts an image using `multipart/form-data`.

**Request parameter**

| Parameter | Type | Required | Description |
|---|---|---:|---|
| `file` | File | Yes | Spine X-ray image |

**Success response**

```json
{
  "result": "No Spine Deformity detected",
  "detected": false,
  "confidence": 96.4
}
```

**Error responses**

```json
{
  "error": "Please choose an X-ray image."
}
```

Common errors include missing files, unsupported formats, unreadable images, oversized uploads, and model availability failures.

---

## Model Information

The application uses a trained CNN model stored in the `models/` directory. Images are:

- Converted to grayscale
- Resized to `224 × 224`
- Normalized by dividing pixel values by `255`
- Passed to the model as a single-image batch

The model predicts a binary probability:

- `prediction > 0.5` → Spine deformity detected
- `prediction <= 0.5` → No spine deformity detected

---

## UI/UX Improvements

- Modern medical-themed design
- Clear upload and preview workspace
- Drag-and-drop interaction
- Responsive two-panel desktop layout
- Loading and error states
- Normal and detected result indicators
- Confidence visualization
- Medical disclaimer
- Reduced-motion accessibility support
- Screen-reader-friendly status updates

---

## Security and Privacy Notes

- Images are processed through the application request.
- Uploaded files are not stored persistently by the current implementation.
- The application should use HTTPS and secure model handling before public deployment.
- No authentication or role-based access is included in the current version.
- Do not upload sensitive patient data to an untrusted or public deployment.

---

## Known Limitations

- The model is a binary classifier and may require further clinical validation.
- Results may vary based on image quality, orientation, and preparation.
- The app is not a substitute for radiologist or clinician review.
- The Flask development server is not intended for production deployment.
- The model runtime must match the model's saved Keras format.

---

## Future Enhancements

- Add detailed deformity type classification
- Include Grad-CAM explainability visualizations
- Add image preprocessing and quality checks
- Save anonymized analysis history
- Add authentication and user roles
- Add automated tests for upload and prediction flows
- Deploy using a production WSGI server
- Integrate monitoring and model logging

---

## Troubleshooting

### Model unavailable

Confirm that the model file exists in `models/` and that the installed TensorFlow and Keras versions support the model format.

### Image cannot be read

Verify that the file is an actual X-ray image and not an unsupported or corrupted file.

### Upload button is disabled

Select a valid JPG, PNG, BMP, or WEBP file smaller than 10 MB.

### Port 5000 is already in use

Stop the existing Flask process or start the app on a different port.

---

## License

Add a project license here if the repository is intended for public distribution. For example, MIT, Apache 2.0, or GPL-3.0.

---

## Author

**Deepesh P.**

GitHub: [DeepeshP04](https://github.com/DeepeshP04)
