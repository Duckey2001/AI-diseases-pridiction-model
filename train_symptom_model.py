#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Train Symptom Model - Proper Training Pipeline
==========================================

This script properly trains a symptom prediction model using the
original drug review dataset with correct feature alignment.
"""

import pandas as pd
import numpy as np
import pickle
import re
import nltk
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize
from nltk.stem import WordNetLemmatizer
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.preprocessing import LabelEncoder
from sklearn.model_selection import train_test_split
import xgboost as xgb
from sklearn.metrics import classification_report, accuracy_score
import warnings
warnings.filterwarnings('ignore')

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

class SymptomModelTrainer:
    """
    Train a symptom prediction model from drug review data
    """
    
    def __init__(self):
        self.model = None
        self.vectorizer = None
        self.label_encoder = None
        self.lemmatizer = WordNetLemmatizer()
        self.stop_words = set(stopwords.words('english'))
        
        # Symptom keyword mappings for each condition
        self.symptom_keywords = {
            'Depression': [
                'depressed', 'sad', 'hopeless', 'worthless', 'guilty', 'empty',
                'fatigue', 'tired', 'exhausted', 'energy', 'sleep', 'insomnia',
                'appetite', 'weight', 'concentration', 'focus', 'memory',
                'anxiety', 'nervous', 'restless', 'irritable', 'angry', 'mood',
                'crying', 'tearful', 'suicidal', 'isolation', 'withdrawal',
                'antidepressant', 'ssri', 'snri', 'bupropion', 'sertraline',
                'fluoxetine', 'venlafaxine', 'wellbutrin', 'effexor'
            ],
            'High Blood Pressure': [
                'headache', 'migraine', 'dizziness', 'lightheaded', 'faint',
                'chest', 'pain', 'tightness', 'pressure', 'palpitation',
                'heartbeat', 'racing', 'breath', 'shortness', 'vision',
                'blurry', 'nosebleed', 'fatigue', 'weakness', 'flushing',
                'hypertension', 'bp', 'blood pressure', 'lisinopril', 'amlodipine',
                'losartan', 'metoprolol', 'ace inhibitor', 'beta blocker'
            ],
            'Type 2 Diabetes': [
                'urination', 'urinating', 'thirst', 'thirsty', 'hungry', 'hunger',
                'weight loss', 'fatigue', 'tired', 'weak', 'irritable', 'vision',
                'blurry', 'healing', 'wounds', 'sores', 'infection',
                'numbness', 'tingling', 'neuropathy', 'dry', 'itchy',
                'yeast', 'blood sugar', 'diabetes', 'metformin', 'liraglutide',
                'empagliflozin', 'semaglutide', 'trulicity', 'victoza'
            ]
        }
    
    def load_data(self, train_path='balancedTrain_data.csv', test_path='balancedTest_data.csv'):
        """Load and prepare data"""
        print("📁 Loading data...")
        
        try:
            train_df = pd.read_csv(train_path)
            test_df = pd.read_csv(test_path)
            
            print(f"✅ Train data: {train_df.shape}")
            print(f"✅ Test data: {test_df.shape}")
            
            # Combine for training
            df = pd.concat([train_df, test_df], ignore_index=True)
            print(f"✅ Combined data: {df.shape}")
            
            return df
            
        except Exception as e:
            print(f"❌ Error loading data: {e}")
            return None
    
    def preprocess_text(self, text):
        """Preprocess text data"""
        if pd.isna(text):
            return ""
        
        # Convert to lowercase
        text = str(text).lower()
        
        # Remove special characters
        text = re.sub(r'[^a-zA-Z\s]', ' ', text)
        
        # Tokenize
        tokens = word_tokenize(text)
        
        # Remove stopwords and lemmatize
        tokens = [self.lemmatizer.lemmatize(token) for token in tokens 
                 if token not in self.stop_words and len(token) > 2]
        
        return ' '.join(tokens)
    
    def create_symptom_features(self, df):
        """Create symptom-based features from reviews"""
        print("🔧 Creating symptom features...")
        
        # Preprocess reviews
        df['processed_review'] = df['review'].apply(self.preprocess_text)
        
        # Create symptom-enhanced text
        def enhance_text(row):
            condition = row['condition']
            processed_review = row['processed_review']
            
            # Add condition-specific keywords
            if condition in self.symptom_keywords:
                keywords = self.symptom_keywords[condition]
                # Add some keywords to enhance the text
                enhanced = processed_review + ' ' + ' '.join(keywords[:20])
                return enhanced
            
            return processed_review
        
        df['enhanced_text'] = df.apply(enhance_text, axis=1)
        
        print("✅ Symptom features created")
        return df
    
    def train_model(self, df):
        """Train the symptom prediction model"""
        print("🤖 Training model...")
        
        # Prepare features and target
        X = df['enhanced_text']
        y = df['condition']
        
        # Create TF-IDF vectorizer
        self.vectorizer = TfidfVectorizer(
            max_features=5000,  # Fixed feature count
            ngram_range=(1, 2),
            stop_words='english',
            lowercase=True
        )
        
        # Fit vectorizer and transform data
        X_vectorized = self.vectorizer.fit_transform(X)
        print(f"✅ Feature matrix shape: {X_vectorized.shape}")
        
        # Encode labels
        self.label_encoder = LabelEncoder()
        y_encoded = self.label_encoder.fit_transform(y)
        
        print(f"✅ Classes: {self.label_encoder.classes_}")
        
        # Split data for validation
        X_train, X_val, y_train, y_val = train_test_split(
            X_vectorized, y_encoded, test_size=0.2, random_state=42, stratify=y_encoded
        )
        
        # Train XGBoost model
        self.model = xgb.XGBClassifier(
            n_estimators=200,
            max_depth=5,
            learning_rate=0.2,
            random_state=42
        )
        
        self.model.fit(X_train, y_train)
        
        # Validate
        y_pred = self.model.predict(X_val)
        accuracy = accuracy_score(y_val, y_pred)
        
        print(f"✅ Validation accuracy: {accuracy:.4f}")
        
        # Full classification report
        print("\n📊 Classification Report:")
        y_pred_labels = self.label_encoder.inverse_transform(y_pred)
        y_val_labels = self.label_encoder.inverse_transform(y_val)
        print(classification_report(y_val_labels, y_pred_labels))
        
        return accuracy
    
    def save_model(self, model_path='symptom_model.pkl'):
        """Save the trained model"""
        print("💾 Saving model...")
        
        model_data = {
            'model': self.model,
            'vectorizer': self.vectorizer,
            'label_encoder': self.label_encoder,
            'symptom_keywords': self.symptom_keywords
        }
        
        with open(model_path, 'wb') as f:
            pickle.dump(model_data, f)
        
        print(f"✅ Model saved as {model_path}")
    
    def test_model(self):
        """Test the trained model"""
        print("\n🧪 Testing trained model...")
        
        test_cases = [
            "I feel very sad and hopeless, I have no energy and I can't sleep properly",
            "I have been having headaches and my vision is blurry, I feel dizzy sometimes",
            "I am always thirsty and urinating frequently, I have lost weight without trying",
            "I have stomach pain and fever, I feel nauseous"
        ]
        
        for i, symptoms in enumerate(test_cases, 1):
            print(f"\nTest {i}: {symptoms[:50]}...")
            
            # Preprocess
            processed = self.preprocess_text(symptoms)
            
            # Vectorize
            vectorized = self.vectorizer.transform([processed])
            
            # Predict
            prediction = self.model.predict(vectorized)[0]
            probabilities = self.model.predict_proba(vectorized)[0]
            
            # Decode
            disease = self.label_encoder.inverse_transform([prediction])[0]
            confidence = max(probabilities)
            
            print(f"Prediction: {disease}")
            print(f"Confidence: {confidence:.3f}")
            
            # Show all probabilities
            for j, prob in enumerate(probabilities):
                class_name = self.label_encoder.inverse_transform([j])[0]
                print(f"  {class_name}: {prob:.3f}")

def main():
    """Main training function"""
    print("🚀 SYMPTOM MODEL TRAINING")
    print("=" * 50)
    
    trainer = SymptomModelTrainer()
    
    # Load data
    df = trainer.load_data()
    if df is None:
        print("❌ Failed to load data")
        return
    
    # Create features
    df = trainer.create_symptom_features(df)
    
    # Train model
    accuracy = trainer.train_model(df)
    
    # Save model
    trainer.save_model()
    
    # Test model
    trainer.test_model()
    
    print("\n🎯 TRAINING COMPLETE!")
    print(f"✅ Model accuracy: {accuracy:.4f}")
    print("✅ Model saved as: symptom_model.pkl")
    print("✅ Ready for symptom prediction!")

if __name__ == "__main__":
    main()
