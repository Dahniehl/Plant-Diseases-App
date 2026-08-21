# TomatoScan — Plant Disease Detection, Classification & Recommendation System
**Final Year Project | Department of Computer Science and Information Technology**
**Federal University Dutsin-Ma, Katsina State, Nigeria**

---

## Project Overview
TomatoScan is a web-based application that uses a ResNet-50 Convolutional Neural Network
to detect and classify tomato plant diseases from leaf images. The system supports 10 classes
(9 disease categories + healthy) and provides detailed management recommendations for each
detected condition.

## Project Structure
```
plant_disease_app/
│
├── app.py                        # Flask web application (main entry point)
├── train_model.py                # ResNet-50 model training script
├── requirements.txt              # Python dependencies
│
├── model/
│   └── plant_disease_model.h5   # Saved trained model (generated after training)
│
├── utils/
│   ├── predict.py               # Image preprocessing & inference
│   └── recommendations.py       # Disease recommendations database
│
├── templates/
│   └── index.html               # Main web interface
│
└── static/
    ├── css/style.css            # Stylesheet
    └── js/app.js                # Frontend JavaScript
```

## Setup Instructions

### Step 1: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 2: Download the PlantVillage Dataset
- Download the PlantVillage dataset from Kaggle:
  https://www.kaggle.com/datasets/emmarex/plantdisease
- Extract and locate the tomato folder (should contain 10 subfolders, one per class)

### Step 3: Train the Model
```bash
python train_model.py --data_dir /path/to/PlantVillage/Tomato
```
This will:
- Train ResNet-50 in two phases (head training + fine-tuning)
- Save the best model to `model/plant_disease_model.h5`
- Save training history and confusion matrix plots to `model/`

Training time: approximately 1–3 hours depending on your GPU/CPU.

### Step 4: Run the Web Application
```bash
python app.py
```
Open your browser and navigate to: **http://127.0.0.1:5000**

---

## Disease Classes Supported
| Class | Disease |
|-------|---------|
| 0 | Tomato Bacterial Spot |
| 1 | Tomato Early Blight |
| 2 | Tomato Late Blight |
| 3 | Tomato Leaf Mold |
| 4 | Tomato Septoria Leaf Spot |
| 5 | Tomato Spider Mites |
| 6 | Tomato Target Spot |
| 7 | Tomato Yellow Leaf Curl Virus |
| 8 | Tomato Mosaic Virus |
| 9 | Tomato Healthy |

---

## Technology Stack
- **Model**: ResNet-50 (Transfer Learning) — TensorFlow/Keras
- **Backend**: Python 3.9+, Flask 2.x
- **Frontend**: HTML5, CSS3, JavaScript
- **Image Processing**: Pillow, NumPy
- **Dataset**: PlantVillage (tomato subset, 18,160 images)

---

## API Endpoints
| Endpoint | Method | Description |
|----------|--------|-------------|
| `/` | GET | Main upload interface |
| `/predict` | POST | Upload image, returns JSON with classification + recommendation |
| `/health` | GET | Health check — confirms model is loaded |

### Example `/predict` Response
```json
{
  "success": true,
  "class_name": "Tomato_Early_Blight",
  "display_name": "Tomato Early Blight",
  "confidence": 97.43,
  "pathogen": "Alternaria solani",
  "description": "Early Blight is one of the most common tomato diseases...",
  "symptoms": ["Dark brown spots with concentric rings...", "..."],
  "management": ["Apply fungicides containing chlorothalonil...", "..."],
  "severity": "Moderate",
  "all_probs": { "Tomato_Early_Blight": 97.43, "Tomato_Healthy": 1.22, ... }
}
```

---

## Notes for Chapter 4 (Screenshots)
When running the application, capture screenshots of:
1. The home/upload page (empty state)
2. A leaf image loaded in the dropzone (preview state)
3. A result page showing a disease detection (e.g., Early Blight)
4. A result page showing a healthy classification
5. The probability bar chart section
6. The confusion matrix (`model/confusion_matrix.png`)
7. The training history plot (`model/training_history.png`)
