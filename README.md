# 🌱 Soil Health Analyzer

A Machine Learning-based web application that analyzes soil health using soil parameters and recommends suitable fertilizers to improve crop productivity and soil fertility.

## Project Overview

The Soil Health Analyzer predicts the most suitable fertilizer based on soil nutrient values such as Nitrogen (N), Phosphorus (P), Potassium (K), pH, moisture, temperature, humidity, and rainfall. The application uses a trained Machine Learning model to provide quick and accurate recommendations through a web interface.

## Features

- Soil health analysis
- Fertilizer recommendation
- Crop recommendation (optional)
- User-friendly web interface
- Machine Learning-based prediction
- Fast and accurate results

## Tech Stack

### Frontend
- HTML5
- CSS3
- JavaScript

### Backend
- Python
- Flask

### Machine Learning
- Scikit-learn
- Pandas
- NumPy

### Model Storage
- Joblib

### Tools
- VS Code
- Git
- GitHub

## Project Structure

```text
Soil-Health-Analyzer/
│
├── app.py
├── train.py
├── dataset.csv
├── model.pkl
├── requirements.txt
├── README.md
│
├── templates/
│   ├── index.html
│   └── result.html
│
├── static/
│   ├── style.css
│   └── script.js
│
└── images/
```

## Dataset

The dataset contains the following attributes:

- Nitrogen (N)
- Phosphorus (P)
- Potassium (K)
- Temperature
- Humidity
- Moisture
- Rainfall
- Soil pH
- Soil Type
- Crop Type
- Fertilizer

## Workflow

1. Load Dataset
2. Data Preprocessing
3. Feature Selection
4. Train Machine Learning Model
5. Evaluate Model
6. Save Model
7. Deploy with Flask
8. Predict Fertilizer

## Machine Learning Algorithm

Random Forest Classifier

## Data Preprocessing

- Handle missing values
- Remove duplicate records
- Label Encoding
- Train-Test Split
- Feature Scaling (if required)

## Input Parameters

- Nitrogen
- Phosphorus
- Potassium
- Temperature
- Humidity
- Moisture
- Rainfall
- Soil pH

## Output

- Recommended Fertilizer
- Soil Health Status
- Crop Recommendation

## System Architecture

```text
User
  │
  ▼
Web Interface
  │
  ▼
Flask Backend
  │
  ▼
Machine Learning Model
  │
  ▼
Prediction
  │
  ▼
Result
```

## Installation

Clone the repository

```bash
git clone https://github.com/yourusername/Soil-Health-Analyzer.git
```

Move to the project folder

```bash
cd Soil-Health-Analyzer
```

Install dependencies

```bash
pip install -r requirements.txt
```

Run the application

```bash
python app.py
```

Open the application in your browser

```text
http://127.0.0.1:5000/
```

## Requirements

```text
Flask
pandas
numpy
scikit-learn
joblib
```
## Applications

- Smart Agriculture
- Precision Farming
- Fertilizer Recommendation
- Soil Testing Laboratories
- Agricultural Research
- Farmer Advisory Systems

## Future Enhancements

- Mobile Application
- Weather API Integration
- IoT Sensor Integration
- Cloud Deployment
- GPS-Based Recommendations
- Deep Learning Models
- Multi-language Support
- Real-time Soil Monitoring

## License
This project is licensed under the MIT License.
## Author
**VyshnaviReddy**
- Python
- SQL
- Machine Learning
- Flask
- HTML
- CSS

