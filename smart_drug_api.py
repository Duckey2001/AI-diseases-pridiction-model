from flask import Flask, request, jsonify, render_template_string
from flask_cors import CORS
import pickle
import pandas as pd
import numpy as np
import re
import nltk
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize
from nltk.stem import WordNetLemmatizer
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.preprocessing import StandardScaler, LabelEncoder
from scipy.sparse import hstack
import os

app = Flask(__name__)
CORS(app)

# Global variables for model components
model_data = None
model = None
vectorizer = None
scaler = None
label_encoder = None

def load_model():
    """Load the trained model and preprocessing components"""
    global model_data, model, vectorizer, scaler, label_encoder
    
    try:
        # Try to load the saved model
        if os.path.exists('drug_classifier_model.pkl'):
            with open('drug_classifier_model.pkl', 'rb') as f:
                model_data = pickle.load(f)
            
            model = model_data['model']
            vectorizer = model_data['vectorizer']
            scaler = model_data['scaler']
            label_encoder = model_data['label_encoder']
            
            print("Model loaded successfully!")
            return True
        else:
            print("Model file not found. Please run the training pipeline first.")
            return False
    except Exception as e:
        print(f"Error loading model: {e}")
        return False

def preprocess_text(text):
    """Preprocess text data for NLP"""
    if pd.isna(text) or text == '':
        return ""
    
    # Convert to lowercase
    text = text.lower()
    
    # Remove special characters and numbers
    text = re.sub(r'[^a-zA-Z\s]', '', text)
    
    # Tokenize
    tokens = word_tokenize(text)
    
    # Remove stopwords
    stop_words = set(stopwords.words('english'))
    tokens = [token for token in tokens if token not in stop_words]
    
    # Lemmatize
    lemmatizer = WordNetLemmatizer()
    tokens = [lemmatizer.lemmatize(token) for token in tokens]
    
    return ' '.join(tokens)

def analyze_sentiment(text):
    """Simple sentiment analysis"""
    positive_words = ['good', 'great', 'excellent', 'effective', 'helped', 'improved', 'better', 'relief']
    negative_words = ['bad', 'terrible', 'worse', 'ineffective', 'side', 'problem', 'pain', 'worse']
    
    words = text.lower().split()
    score = 50  # neutral
    
    for word in words:
        if word in positive_words:
            score += 10
        if word in negative_words:
            score -= 10
    
    return max(0, min(100, score))

def get_recommendations(condition):
    """Get recommendations based on condition"""
    recommendations = {
        'Depression': [
            'Consider SSRIs or SNRIs as first-line treatment',
            'Monitor for mood changes and side effects',
            'Regular follow-up recommended every 4-6 weeks',
            'Consider therapy alongside medication'
        ],
        'High Blood Pressure': [
            'ACE inhibitors or calcium channel blockers recommended',
            'Monitor blood pressure twice daily',
            'Low-sodium diet and regular exercise',
            'Follow-up in 2-4 weeks to check response'
        ],
        'Type 2 Diabetes': [
            'Metformin is typically first-line treatment',
            'Monitor blood glucose levels regularly',
            'Dietary modifications and weight management',
            'Consider GLP-1 agonists if additional control needed'
        ]
    }
    
    return recommendations.get(condition, ['Consult with healthcare provider'])

@app.route('/')
def home():
    """Serve the main interface"""
    return render_template_string(open('smart_drug_interface.html').read())

@app.route('/api/predict', methods=['POST'])
def predict():
    """API endpoint for making predictions"""
    try:
        data = request.json
        drug_name = data.get('drugName', '')
        rating = int(data.get('rating', 5))
        review_text = data.get('reviewText', '')
        
        if not drug_name or not review_text:
            return jsonify({'error': 'Drug name and review text are required'}), 400
        
        if model is None:
            return jsonify({'error': 'Model not loaded'}), 500
        
        # Preprocess input
        processed_review = preprocess_text(review_text)
        review_length = len(processed_review)
        word_count = len(processed_review.split())
        
        # Create feature vector
        text_features = vectorizer.transform([processed_review])
        
        # Numerical features (drug_name_encoded set to 0 as placeholder)
        numerical_features = np.array([[rating, 10, review_length, word_count, 0]])  # usefulCount set to 10 as default
        numerical_scaled = scaler.transform(numerical_features)
        
        # Combine features
        features = hstack([text_features, numerical_scaled])
        
        # Make prediction
        prediction = model.predict(features)[0]
        prediction_proba = model.predict_proba(features)[0]
        
        # Convert to readable format
        predicted_condition = label_encoder.inverse_transform([prediction])[0]
        
        # Create probability distribution
        probabilities = []
        for i, prob in enumerate(prediction_proba):
            probabilities.append({
                'condition': label_encoder.inverse_transform([i])[0],
                'probability': float(prob * 100)
            })
        
        # Sort by probability
        probabilities.sort(key=lambda x: x['probability'], reverse=True)
        
        # Get sentiment analysis
        sentiment_score = analyze_sentiment(review_text)
        
        # Get recommendations
        recommendations = get_recommendations(predicted_condition)
        
        response = {
            'predictedCondition': predicted_condition,
            'probabilities': probabilities,
            'confidence': float(max(prediction_proba) * 100),
            'recommendations': recommendations,
            'sentiment': sentiment_score,
            'processedReview': processed_review
        }
        
        return jsonify(response)
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/health')
def health():
    """Health check endpoint"""
    return jsonify({
        'status': 'healthy',
        'model_loaded': model is not None,
        'version': '1.0.0'
    })

if __name__ == '__main__':
    # Download NLTK data if needed
    try:
        nltk.data.find('tokenizers/punkt')
    except LookupError:
        nltk.download('punkt')
    
    try:
        nltk.data.find('corpora/stopwords')
    except LookupError:
        nltk.download('stopwords')
    
    try:
        nltk.data.find('corpora/wordnet')
    except LookupError:
        nltk.download('wordnet')
    
    # Load the model
    if load_model():
        print("Starting Smart Drug Classifier API...")
        app.run(debug=True, host='0.0.0.0', port=5000)
    else:
        print("Failed to load model. Please train the model first.")
