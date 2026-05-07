#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Symptom Prediction Model - Using Trained ML Model
==============================================

This script uses the trained drug review classifier to predict
diseases based on symptom descriptions.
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
import warnings
warnings.filterwarnings('ignore')

class SymptomPredictor:
    """
    Symptom-based disease prediction using trained ML model
    """
    
    def __init__(self):
        self.model = None
        self.vectorizer = None
        self.label_encoder = None
        self.lemmatizer = WordNetLemmatizer()
        self.stop_words = set(stopwords.words('english'))
        
        # Disease-specific symptom keywords
        self.disease_symptoms = {
            'Depression': [
                'depressed', 'sad', 'hopeless', 'worthless', 'guilty', 'empty',
                'fatigue', 'tired', 'exhausted', 'no energy', 'sleep problems',
                'insomnia', 'sleeping too much', 'appetite loss', 'weight loss',
                'weight gain', 'concentration problems', 'focus issues',
                'memory problems', 'anxiety', 'nervous', 'restless',
                'irritable', 'angry', 'mood swings', 'crying', 'tearful',
                'suicidal', 'self harm', 'isolation', 'withdrawal'
            ],
            'High Blood Pressure': [
                'headache', 'migraine', 'dizziness', 'lightheaded', 'faint',
                'chest pain', 'tightness', 'pressure', 'palpitations',
                'heartbeat', 'racing heart', 'shortness of breath', 'breathing',
                'vision problems', 'blurry vision', 'double vision', 'nosebleeds',
                'fatigue', 'tired', 'weakness', 'flushing', 'red face',
                'blood pressure', 'hypertension', 'high bp', 'stress', 'anxiety'
            ],
            'Type 2 Diabetes': [
                'frequent urination', 'urinating often', 'thirsty', 'excessive thirst',
                'hungry', 'extreme hunger', 'increased hunger', 'weight loss',
                'unexplained weight loss', 'fatigue', 'tired', 'weak', 'irritable',
                'mood changes', 'blurred vision', 'vision problems', 'slow healing',
                'wounds', 'sores', 'infections', 'numbness', 'tingling',
                'hands', 'feet', 'neuropathy', 'dry mouth', 'dry skin', 'itchy',
                'yeast infections', 'blood sugar', 'diabetes', 'high blood sugar'
            ]
        }
        
    def load_model(self, model_path='drug_classifier_model.pkl'):
        """Load the trained model and preprocessing objects"""
        try:
            with open(model_path, 'rb') as f:
                model_data = pickle.load(f)
                self.model = model_data['model']
                self.vectorizer = model_data['vectorizer']
                self.label_encoder = model_data['label_encoder']
                
            print("✅ Model loaded successfully")
            print(f"Model type: {type(self.model).__name__}")
            print(f"Classes: {self.label_encoder.classes_}")
            return True
            
        except Exception as e:
            print(f"❌ Error loading model: {e}")
            return False
    
    def preprocess_text(self, text):
        """Preprocess symptom text for prediction"""
        # Convert to lowercase
        text = text.lower()
        
        # Remove special characters and numbers
        text = re.sub(r'[^a-zA-Z\s]', ' ', text)
        
        # Tokenize
        tokens = word_tokenize(text)
        
        # Remove stopwords and lemmatize
        tokens = [self.lemmatizer.lemmatize(token) for token in tokens 
                 if token not in self.stop_words and len(token) > 2]
        
        return ' '.join(tokens)
    
    def enhance_symptom_text(self, symptoms):
        """Enhance symptom text with disease-specific keywords"""
        processed_symptoms = symptoms.lower()
        enhanced_text = processed_symptoms
        
        # Add related keywords based on symptom patterns
        for disease, keywords in self.disease_symptoms.items():
            for keyword in keywords:
                if keyword in processed_symptoms:
                    # Add related keywords for better prediction
                    related_keywords = [k for k in keywords if k != keyword]
                    enhanced_text += ' ' + ' '.join(related_keywords[:5])  # Add top 5 related
        
        return enhanced_text
    
    def predict_disease(self, symptoms, confidence_threshold=0.3):
        """
        Predict disease based on symptoms
        
        Args:
            symptoms (str): Symptom description
            confidence_threshold (float): Minimum confidence threshold
            
        Returns:
            dict: Prediction results
        """
        if not self.model:
            return {'error': 'Model not loaded'}
        
        try:
            # Enhance symptom text with disease-specific keywords
            enhanced_text = self.enhance_symptom_text(symptoms)
            
            # Preprocess
            processed_text = self.preprocess_text(enhanced_text)
            
            # Vectorize
            text_vector = self.vectorizer.transform([processed_text])
            
            # Predict probabilities
            probabilities = self.model.predict_proba(text_vector)[0]
            
            # Get predictions
            predicted_class = self.model.predict(text_vector)[0]
            predicted_disease = self.label_encoder.inverse_transform([predicted_class])[0]
            
            # Get confidence
            confidence = max(probabilities)
            
            # Check if confidence is too low
            if confidence < confidence_threshold:
                return {
                    'disease': 'Unknown',
                    'confidence': confidence * 100,
                    'probabilities': {
                        'Depression': probabilities[0] * 100,
                        'High Blood Pressure': probabilities[1] * 100,
                        'Type 2 Diabetes': probabilities[2] * 100
                    },
                    'message': 'Symptoms do not match trained conditions. Please consult a healthcare professional.',
                    'threshold_met': False
                }
            
            return {
                'disease': predicted_disease,
                'confidence': confidence * 100,
                'probabilities': {
                    'Depression': probabilities[0] * 100,
                    'High Blood Pressure': probabilities[1] * 100,
                    'Type 2 Diabetes': probabilities[2] * 100
                },
                'threshold_met': True
            }
            
        except Exception as e:
            return {'error': f'Prediction failed: {str(e)}'}
    
    def get_disease_info(self, disease):
        """Get detailed information about a disease"""
        disease_info = {
            'Depression': {
                'description': 'A mental health disorder characterized by persistent sadness and loss of interest.',
                'common_symptoms': [
                    'Persistent sadness or emptiness',
                    'Loss of interest in activities',
                    'Sleep disturbances',
                    'Changes in appetite',
                    'Difficulty concentrating',
                    'Feelings of worthlessness'
                ],
                'treatments': [
                    'SSRIs (Sertraline, Fluoxetine)',
                    'SNRIs (Venlafaxine, Duloxetine)',
                    'Cognitive Behavioral Therapy',
                    'Lifestyle modifications'
                ],
                'medications': [
                    {'name': 'Sertraline', 'dosage': '50-200mg daily', 'type': 'SSRI'},
                    {'name': 'Fluoxetine', 'dosage': '20-60mg daily', 'type': 'SSRI'},
                    {'name': 'Venlafaxine', 'dosage': '75-225mg daily', 'type': 'SNRI'},
                    {'name': 'Bupropion', 'dosage': '150-300mg daily', 'type': 'NDRI'}
                ],
                'color': '#ff00ff'
            },
            'High Blood Pressure': {
                'description': 'A cardiovascular condition where blood pressure is consistently elevated.',
                'common_symptoms': [
                    'Headaches',
                    'Dizziness or lightheadedness',
                    'Chest pain or tightness',
                    'Shortness of breath',
                    'Vision problems',
                    'Nosebleeds'
                ],
                'treatments': [
                    'ACE inhibitors',
                    'Beta blockers',
                    'Calcium channel blockers',
                    'Lifestyle changes'
                ],
                'medications': [
                    {'name': 'Lisinopril', 'dosage': '10-40mg daily', 'type': 'ACE Inhibitor'},
                    {'name': 'Amlodipine', 'dosage': '5-10mg daily', 'type': 'Calcium Channel Blocker'},
                    {'name': 'Losartan', 'dosage': '25-100mg daily', 'type': 'ARB'},
                    {'name': 'Metoprolol', 'dosage': '25-200mg daily', 'type': 'Beta Blocker'}
                ],
                'color': '#00ffff'
            },
            'Type 2 Diabetes': {
                'description': 'A metabolic disorder characterized by high blood sugar levels.',
                'common_symptoms': [
                    'Frequent urination',
                    'Excessive thirst',
                    'Extreme hunger',
                    'Unexplained weight loss',
                    'Fatigue and weakness',
                    'Blurred vision'
                ],
                'treatments': [
                    'Metformin therapy',
                    'GLP-1 agonists',
                    'SGLT2 inhibitors',
                    'Diet and exercise management'
                ],
                'medications': [
                    {'name': 'Metformin', 'dosage': '500-2000mg daily', 'type': 'Biguanide'},
                    {'name': 'Liraglutide', 'dosage': '0.6-1.8mg daily', 'type': 'GLP-1 Agonist'},
                    {'name': 'Empagliflozin', 'dosage': '10-25mg daily', 'type': 'SGLT2 Inhibitor'},
                    {'name': 'Semaglutide', 'dosage': '0.25-1mg weekly', 'type': 'GLP-1 Agonist'}
                ],
                'color': '#00ff00'
            }
        }
        
        return disease_info.get(disease, {
            'description': 'Unknown condition not covered by this system.',
            'common_symptoms': [],
            'treatments': ['Please consult a healthcare professional'],
            'medications': [],
            'color': '#6b7280'
        })
    
    def test_model(self):
        """Test the model with sample symptoms"""
        test_cases = [
            {
                'symptoms': 'I feel very sad and hopeless, I have no energy and I can\'t sleep properly',
                'expected': 'Depression'
            },
            {
                'symptoms': 'I have been having headaches and my vision is blurry, I feel dizzy sometimes',
                'expected': 'High Blood Pressure'
            },
            {
                'symptoms': 'I am always thirsty and urinating frequently, I have lost weight without trying',
                'expected': 'Type 2 Diabetes'
            },
            {
                'symptoms': 'I have stomach pain and fever, I feel nauseous',
                'expected': 'Unknown'
            }
        ]
        
        print("\n🧪 MODEL TESTING")
        print("=" * 50)
        
        for i, test in enumerate(test_cases, 1):
            print(f"\nTest Case {i}:")
            print(f"Symptoms: {test['symptoms']}")
            
            result = self.predict_disease(test['symptoms'])
            
            if 'error' in result:
                print(f"❌ Error: {result['error']}")
            else:
                print(f"Predicted: {result['disease']}")
                print(f"Confidence: {result['confidence']:.1f}%")
                print(f"Expected: {test['expected']}")
                
                if result['disease'] == test['expected']:
                    print("✅ CORRECT")
                else:
                    print("❌ INCORRECT")
                
                print("Probabilities:")
                for disease, prob in result['probabilities'].items():
                    print(f"  {disease}: {prob:.1f}%")

def main():
    """Main function to test the symptom predictor"""
    predictor = SymptomPredictor()
    
    # Load the model
    if not predictor.load_model():
        print("❌ Failed to load model. Please train the model first.")
        return
    
    # Test the model
    predictor.test_model()
    
    print("\n🎯 Symptom predictor is ready!")
    print("Use this class to predict diseases from symptom descriptions.")

if __name__ == "__main__":
    main()
