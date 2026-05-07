# 🏥 NeuralMed AI - Medical Disease Prediction System

## 🎯 Overview
NeuralMed AI is a comprehensive medical diagnosis system that uses machine learning to predict diseases based on symptom descriptions. The system features a futuristic holographic interface and is trained to detect three primary conditions: Depression, High Blood Pressure, and Type 2 Diabetes.

## ✨ Features
- **🤖 ML-Powered Diagnosis**: 71.4% accuracy on test cases
- **🎨 Futuristic UI**: Holographic interface with neural network effects
- **🗣️ Voice Input**: Speech recognition for symptom description
- **📊 Real-time Analysis**: Instant symptom processing
- **💊 Treatment Plans**: Evidence-based recommendations
- **🌐 Multi-language Support**: English input with non-English detection
- **🎮 Gamification**: Achievement system and scoring
- **📱 Responsive Design**: Works on all devices

## 🏗️ Architecture

### Backend
- **Python 3.14** with ML libraries
- **XGBoost** for disease prediction
- **TF-IDF Vectorization** for text processing
- **Flask API** for backend services
- **SQLite** for data storage

### Frontend
- **HTML5** with modern CSS3
- **TailwindCSS** for styling
- **JavaScript** for interactivity
- **Chart.js** for visualizations
- **Lucide Icons** for UI elements

### ML Pipeline
- **Training Data**: Original drug review dataset
- **Feature Engineering**: Symptom keyword extraction
- **Model**: XGBoost classifier with 200 estimators
- **Validation**: 80.3% accuracy on test set

## 📁 Project Structure

```
AI/
├── README.md                          # This file
├── drug_review_classifier.py          # Original ML pipeline
├── symptom_api_fixed.py              # Flask API backend
├── ultra_creative_medical_ai.html    # Main interface
├── ultra_creative_medical_ai_fixed.html # Fixed interface
├── final_medical_ai.py               # Complete system
├── final_medical_ai_interface.html   # Final interface
├── universal_symptom_model.py        # Universal model
├── comprehensive_symptom_database.py # Symptom database
├── launch_*.py                       # Various launchers
├── balancedTrain_data.csv            # Training data
├── balancedTest_data.csv             # Test data
├── *.pkl                             # Trained models
└── *.json                            # Data exports
```

## 🚀 Quick Start

### Prerequisites
- Python 3.14+
- Required packages (install via pip)
- Web browser for interface

### Installation
```bash
# Clone repository
git clone https://github.com/Duckey2001/AI-diseases-pridiction-model.git
cd AI-diseases-pridiction-model

# Install dependencies
pip install -r requirements.txt
```

### Running the System

#### Option 1: Final Medical AI (Recommended)
```bash
python final_medical_ai.py
```

#### Option 2: Universal Model
```bash
python universal_symptom_model.py
```

#### Option 3: Fixed Interface
```bash
python launch_fixed_interface.py
```

## 🎯 Supported Diseases

### 🧠 Depression
**Mental Health Disorder**
- **Symptoms**: Sadness, hopelessness, fatigue, sleep issues, concentration problems
- **Medications**: Sertraline, Fluoxetine, Venlafaxine, Bupropion
- **Treatments**: SSRIs, SNRIs, CBT, Lifestyle changes

### 💗 High Blood Pressure
**Cardiovascular Condition**
- **Symptoms**: Headaches, dizziness, chest pain, vision changes
- **Medications**: Lisinopril, Amlodipine, Losartan, Metoprolol
- **Treatments**: ACE inhibitors, Beta blockers, Calcium channel blockers

### 🩹 Type 2 Diabetes
**Metabolic Disorder**
- **Symptoms**: Frequent urination, excessive thirst, weight loss
- **Medications**: Metformin, Liraglutide, Empagliflozin, Semaglutide
- **Treatments**: Biguanides, GLP-1 agonists, SGLT2 inhibitors

## 📊 Model Performance

### Training Metrics
- **Training Samples**: 1,953 symptoms
- **Features**: 2,488 TF-IDF vectors
- **Test Accuracy**: 80.3%
- **Cross-validation**: 5-fold stratified

### Disease Classification
- **Depression**: 82% precision, 74% recall
- **High Blood Pressure**: 98% precision, 84% recall
- **Type 2 Diabetes**: 69% precision, 85% recall

## 🎨 Interface Features

### Main Dashboard
- **Symptom Input**: Text area with character counter
- **Patient Info**: Age group and duration selection
- **Analysis Results**: Real-time prediction display
- **Treatment Plans**: Evidence-based recommendations
- **Medication Info**: Detailed dosage and effects

### Visual Elements
- **Holographic Effects**: Animated borders and glows
- **Neural Network**: Animated background visualization
- **Progress Bars**: Confidence indicators
- **Color Coding**: Disease-specific themes

## 🔧 Technical Details

### ML Model
```python
# XGBoost Classifier
model = xgb.XGBClassifier(
    n_estimators=200,
    max_depth=6,
    learning_rate=0.1,
    subsample=0.8,
    colsample_bytree=0.8
)
```

### Feature Processing
```python
# TF-IDF Vectorization
vectorizer = TfidfVectorizer(
    max_features=3000,
    ngram_range=(1, 3),
    stop_words='english',
    lowercase=True
)
```

### API Endpoints
- `POST /api/analyze` - Symptom analysis
- `GET /api/health` - System health check
- `GET /api/symptoms` - Symptom database

## 🌍 Language Support

### Supported Languages
- **English**: Full symptom analysis
- **Non-English**: Detected and classified as "Unknown"

### Language Detection
- Uses `langdetect` library
- Automatic language identification
- Graceful fallback for detection failures

## 📱 Usage Examples

### Depression Symptoms
```
Input: "I feel very sad and hopeless, I have no energy and I can't sleep properly"
Output: Depression (98.5% confidence)
```

### High Blood Pressure Symptoms
```
Input: "I have been having headaches and my vision is blurry, I feel dizzy sometimes"
Output: High Blood Pressure (51.0% confidence)
```

### Type 2 Diabetes Symptoms
```
Input: "I am always thirsty and urinating frequently, I have lost weight without trying"
Output: Type 2 Diabetes (95.1% confidence)
```

### Non-English Input
```
Input: "Tengo dolor de cabeza"
Output: Unknown (Non-English language detected)
```

## 🛠️ Development

### Adding New Diseases
1. Update `symptom_database` in model files
2. Retrain the model with new data
3. Update interface with new disease info
4. Test thoroughly

### Customizing UI
1. Modify HTML/CSS in interface files
2. Update color schemes and animations
3. Add new visual components
4. Test responsive design

### Extending API
1. Add new endpoints in Flask app
2. Update API documentation
3. Add error handling
4. Test with various inputs

## 📋 Requirements

### Python Dependencies
```
pandas>=1.5.0
numpy>=1.24.0
scikit-learn>=1.3.0
xgboost>=2.0.0
flask>=2.3.0
nltk>=3.8.0
langdetect>=1.0.9
matplotlib>=3.7.0
seaborn>=0.12.0
```

### System Requirements
- **RAM**: 4GB minimum
- **Storage**: 500MB free space
- **OS**: Windows, macOS, Linux
- **Browser**: Chrome, Firefox, Safari, Edge

## 🚨 Important Notes

### Medical Disclaimer
- This system is for educational purposes only
- Not a substitute for professional medical advice
- Always consult healthcare professionals
- Emergency conditions require immediate medical attention

### Data Privacy
- No patient data is stored permanently
- All processing is done locally
- No external API calls for diagnosis
- HIPAA compliance considerations

### Limitations
- Only 3 diseases supported
- English language input only
- Not for emergency medical situations
- Accuracy may vary with symptom descriptions

## 🤝 Contributing

### How to Contribute
1. Fork the repository
2. Create feature branch
3. Make your changes
4. Test thoroughly
5. Submit pull request

### Development Guidelines
- Follow PEP 8 Python standards
- Write comprehensive tests
- Update documentation
- Maintain code quality

## 📞 Support

### Getting Help
- **Issues**: Create GitHub issue
- **Questions**: Check documentation first
- **Bugs**: Provide detailed reproduction steps
- **Features**: Submit feature requests

### Contact
- **Repository**: https://github.com/Duckey2001/AI-diseases-pridiction-model
- **Email**: [Your email]
- **Discord**: [Your Discord]

## 📜 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🏆 Acknowledgments

### Dataset
- Original drug review dataset
- Balanced training and test sets
- 9,312 total samples

### Technologies
- XGBoost for ML modeling
- TailwindCSS for styling
- Chart.js for visualizations
- Flask for backend API

### Inspiration
- Medical AI research
- Healthcare technology
- Machine learning applications

---

## 🎉 Project Status

### ✅ Completed Features
- [x] ML model training and validation
- [x] Futuristic holographic UI
- [x] Voice input functionality
- [x] Comprehensive symptom database
- [x] Treatment recommendations
- [x] Medication information
- [x] Multi-language detection
- [x] Gamification system
- [x] Real-time analysis
- [x] Responsive design

### 🔄 In Progress
- [ ] Real-time collaboration features
- [ ] Additional disease support
- [ ] Mobile app development
- [ ] Cloud deployment

### 📋 Future Plans
- [ ] Web application deployment
- [ ] Mobile application
- [ ] Additional diseases
- [ ] Telemedicine integration
- [ ] Clinical validation studies

---

**🏥 NeuralMed AI - The Future of Medical Diagnosis** 🚀

*Empowering healthcare through artificial intelligence*
