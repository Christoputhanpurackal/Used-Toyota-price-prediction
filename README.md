# Toyota Car Price Prediction

A Flask-based web application that predicts Toyota car prices using machine learning.

## 📋 Project Overview

This project uses a trained machine learning model to predict the price of Toyota cars based on various features such as:
- **Model**: Type of Toyota car (GT86, Corolla, RAV4, etc.)
- **Fuel Type**: Petrol, Diesel, Hybrid, or Other
- **Year**: Manufacturing year
- **Transmission**: Manual, Automatic, Semi-Auto, or Other
- **Engine Size**: Engine capacity in liters

## 📁 Project Structure

```
machine learning/
├── app.py                 # Main Flask application
├── toyota.csv            # Dataset used for training
├── toyota.pkl            # Trained machine learning model (pickle format)
├── README.md             # This file
└── templates/
    ├── index.html        # Home page with prediction form
    └── result.html       # Results page displaying predictions
```

## 🚀 Getting Started

### Prerequisites

- Python 3.7+
- Flask
- NumPy
- Scikit-learn (for model)

### Installation

1. **Clone or download this project** to your local machine

2. **Install required packages**:
   ```bash
   pip install flask numpy scikit-learn
   ```

3. **Ensure model file exists**:
   - Make sure `toyota.pkl` is in the project root directory
   - The model should be pre-trained and serialized using pickle

### Running the Application

1. **Navigate to the project directory**:
   ```bash
   cd "d:\machine learning"
   ```

2. **Run the Flask app**:
   ```bash
   python app.py
   ```

3. **Open your browser** and navigate to:
   ```
   http://localhost:5000
   ```

## 📊 Available Car Models

- GT86
- Corolla
- RAV4
- Yaris
- Auris
- Aygo
- C-HR
- Prius
- Avensis
- Verso
- Hilux
- PROACE VERSO
- Land Cruiser
- Supra
- Camry
- Verso-S
- IQ
- Urban Cruiser

## 🔧 Fuel Types

- Petrol
- Diesel
- Hybrid
- Other

## ⚙️ Transmission Types

- Manual
- Automatic
- Semi-Auto
- Other

## 🎯 How It Works

1. **User Input**: Users fill out the form on the home page with car specifications
2. **Feature Encoding**: The app converts categorical features (model, fuel type, transmission) to numerical values
3. **Prediction**: The trained model predicts the car price based on the input features
4. **Results Display**: The predicted price is displayed on the results page

## 📝 Data Source

The model was trained on `toyota.csv`, which contains historical Toyota car data with pricing information.

## 🛠️ Configuration

The feature mappings are defined in `app.py`:
- `model_mapping`: Maps car models to integer codes
- `fuel_mapping`: Maps fuel types to integer codes
- `trans_mapping`: Maps transmission types to integer codes

These mappings must match the encoding used during model training.

## ⚠️ Important Notes

- Ensure the `toyota.pkl` model file path in `app.py` is correct for your system
- The model predictions are based on the training data; accuracy may vary outside the training range
- Engine sizes are predefined in the application; add more sizes to `engine_sizes` list if needed

## 📧 Support

For issues or improvements, please review the code and ensure all dependencies are properly installed.

## 📄 License

This project is created for educational and demonstration purposes.
