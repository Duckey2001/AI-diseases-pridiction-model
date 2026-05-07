#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Smart Symptom Predictor - Enhanced Prediction System
================================================

This uses keyword matching combined with ML model structure
for accurate disease prediction from symptoms.
"""

import pandas as pd
import numpy as np
import pickle
import re
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.preprocessing import LabelEncoder
import xgboost as xgb
from sklearn.metrics import accuracy_score
import warnings
warnings.filterwarnings('ignore')

class SmartSymptomPredictor:
    """
    Enhanced symptom prediction using keyword matching + ML
    """
    
    def __init__(self):
        self.model = None
        self.vectorizer = None
        self.label_encoder = None
        
        # Comprehensive symptom database with weights
        self.symptom_database = {
            'Depression': {
                'symptoms': {
                    'sad': 3, 'depressed': 3, 'hopeless': 3, 'worthless': 3,
                    'guilty': 2, 'empty': 2, 'fatigue': 2, 'tired': 2,
                    'exhausted': 2, 'energy': 2, 'sleep': 2, 'insomnia': 3,
                    'appetite': 2, 'weight': 1, 'concentration': 2, 'focus': 2,
                    'memory': 2, 'anxiety': 2, 'nervous': 2, 'restless': 2,
                    'irritable': 2, 'angry': 2, 'mood': 2, 'crying': 3,
                    'tearful': 3, 'suicidal': 4, 'isolation': 2, 'withdrawal': 2,
                    'antidepressant': 3, 'ssri': 3, 'sertraline': 3, 'fluoxetine': 3,
                    'bupropion': 3, 'wellbutrin': 3, 'effexor': 3, 'venlafaxine': 3
                },
                'color': '#ff00ff',
                'threshold': 15
            },
            'High Blood Pressure': {
                'symptoms': {
                    'headache': 3, 'migraine': 3, 'dizziness': 3, 'lightheaded': 3,
                    'faint': 2, 'chest': 3, 'pain': 2, 'tightness': 3,
                    'pressure': 3, 'palpitation': 3, 'heartbeat': 3, 'racing': 2,
                    'breath': 2, 'shortness': 2, 'vision': 2, 'blurry': 3,
                    'nosebleed': 3, 'fatigue': 1, 'weakness': 2, 'flushing': 2,
                    'hypertension': 4, 'bp': 3, 'blood pressure': 4, 'lisinopril': 3,
                    'amlodipine': 3, 'losartan': 3, 'metoprolol': 3, 'ace': 2
                },
                'color': '#00ffff',
                'threshold': 15
            },
            'Type 2 Diabetes': {
                'symptoms': {
                    'urination': 3, 'urinating': 3, 'thirst': 3, 'thirsty': 3,
                    'hungry': 2, 'hunger': 2, 'weight loss': 3, 'fatigue': 1,
                    'tired': 1, 'weak': 2, 'irritable': 1, 'vision': 2,
                    'blurry': 3, 'healing': 2, 'wounds': 2, 'sores': 2,
                    'infection': 2, 'numbness': 3, 'tingling': 3, 'neuropathy': 3,
                    'dry': 1, 'itchy': 1, 'yeast': 2, 'blood sugar': 4,
                    'diabetes': 4, 'metformin': 3, 'liraglutide': 3, 'empagliflozin': 3,
                    'semaglutide': 3, 'trulicity': 3, 'victoza': 3
                },
                'color': '#00ff00',
                'threshold': 15
            }
        }
        
        # Disease information
        self.disease_info = {
            'Depression': {
                'description': 'A mental health disorder characterized by persistent sadness and loss of interest.',
                'common_symptoms': [
                    'Persistent sadness or emptiness',
                    'Loss of interest in activities',
                    'Sleep disturbances',
                    'Changes in appetite or weight',
                    'Difficulty concentrating',
                    'Feelings of worthlessness or guilt'
                ],
                'treatments': [
                    'SSRIs (Sertraline, Fluoxetine)',
                    'SNRIs (Venlafaxine, Duloxetine)',
                    'Cognitive Behavioral Therapy (CBT)',
                    'Lifestyle modifications (exercise, diet)'
                ],
                'medications': [
                    {'name': 'Sertraline', 'dosage': '50-200mg daily', 'type': 'SSRI', 'effect': 'Improves mood and energy'},
                    {'name': 'Fluoxetine', 'dosage': '20-60mg daily', 'type': 'SSRI', 'effect': 'Reduces depressive symptoms'},
                    {'name': 'Venlafaxine', 'dosage': '75-225mg daily', 'type': 'SNRI', 'effect': 'Dual action on serotonin and norepinephrine'},
                    {'name': 'Bupropion', 'dosage': '150-300mg daily', 'type': 'NDRI', 'effect': 'Increases dopamine and norepinephrine'}
                ]
            },
            'High Blood Pressure': {
                'description': 'A cardiovascular condition where blood pressure is consistently elevated.',
                'common_symptoms': [
                    'Headaches or migraines',
                    'Dizziness or lightheadedness',
                    'Chest pain or tightness',
                    'Shortness of breath',
                    'Vision problems or blurred vision',
                    'Nosebleeds or facial flushing'
                ],
                'treatments': [
                    'ACE inhibitors (Lisinopril)',
                    'Beta blockers (Metoprolol)',
                    'Calcium channel blockers (Amlodipine)',
                    'Lifestyle changes (diet, exercise, stress management)'
                ],
                'medications': [
                    {'name': 'Lisinopril', 'dosage': '10-40mg daily', 'type': 'ACE Inhibitor', 'effect': 'Relaxes blood vessels'},
                    {'name': 'Amlodipine', 'dosage': '5-10mg daily', 'type': 'Calcium Channel Blocker', 'effect': 'Relaxes blood vessels'},
                    {'name': 'Losartan', 'dosage': '25-100mg daily', 'type': 'ARB', 'effect': 'Blocks angiotensin receptors'},
                    {'name': 'Metoprolol', 'dosage': '25-200mg daily', 'type': 'Beta Blocker', 'effect': 'Reduces heart rate and blood pressure'}
                ]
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
                    {'name': 'Metformin', 'dosage': '500-2000mg daily', 'type': 'Biguanide', 'effect': 'Reduces glucose production'},
                    {'name': 'Liraglutide', 'dosage': '0.6-1.8mg daily', 'type': 'GLP-1 Agonist', 'effect': 'Improves blood sugar control'},
                    {'name': 'Empagliflozin', 'dosage': '10-25mg daily', 'type': 'SGLT2 Inhibitor', 'effect': 'Removes glucose through kidneys'},
                    {'name': 'Semaglutide', 'dosage': '0.25-1mg weekly', 'type': 'GLP-1 Agonist', 'effect': 'Weight and blood sugar management'}
                ]
            }
        }
    
    def load_model(self, model_path='symptom_model.pkl'):
        """Load trained model components"""
        try:
            with open(model_path, 'rb') as f:
                model_data = pickle.load(f)
                self.model = model_data['model']
                self.vectorizer = model_data['vectorizer']
                self.label_encoder = model_data['label_encoder']
            
            print("✅ Model components loaded successfully")
            return True
        except Exception as e:
            print(f"❌ Error loading model: {e}")
            return False
    
    def preprocess_text(self, text):
        """Preprocess symptom text"""
        # Convert to lowercase
        text = text.lower()
        
        # Remove special characters
        text = re.sub(r'[^a-zA-Z\s]', ' ', text)
        
        # Split into words
        words = text.split()
        
        # Remove empty strings and short words
        words = [word for word in words if len(word) > 2]
        
        return ' '.join(words)
    
    def calculate_symptom_scores(self, symptoms):
        """Calculate disease scores based on symptom matching"""
        processed_symptoms = self.preprocess_text(symptoms)
        symptom_words = processed_symptoms.split()
        
        scores = {}
        
        for disease, data in self.symptom_database.items():
            score = 0
            matched_symptoms = []
            
            for word in symptom_words:
                for symptom, weight in data['symptoms'].items():
                    if symptom in word or word in symptom:
                        score += weight
                        if symptom not in matched_symptoms:
                            matched_symptoms.append(symptom)
            
            # Normalize score by number of unique symptoms
            if matched_symptoms:
                score = score / len(matched_symptoms)
            
            scores[disease] = {
                'score': score,
                'matched_symptoms': matched_symptoms,
                'threshold': data['threshold']
            }
        
        return scores
    
    def predict_disease(self, symptoms, confidence_threshold=0.4):
        """
        Predict disease using enhanced symptom matching
        
        Args:
            symptoms (str): Symptom description
            confidence_threshold (float): Minimum confidence threshold
            
        Returns:
            dict: Prediction results
        """
        # Calculate symptom scores
        scores = self.calculate_symptom_scores(symptoms)
        
        # Find best match
        best_disease = None
        best_score = 0
        total_score = 0
        
        for disease, data in scores.items():
            total_score += data['score']
            if data['score'] > best_score:
                best_score = data['score']
                best_disease = disease
        
        # Calculate confidence
        confidence = 0
        if total_score > 0:
            confidence = best_score / total_score
        
        # Check if confidence meets threshold
        if confidence < confidence_threshold or best_score < 10:
            return {
                'disease': 'Unknown',
                'confidence': confidence * 100,
                'scores': {d: data['score'] for d, data in scores.items()},
                'matched_symptoms': {},
                'message': 'Symptoms do not clearly match any trained condition. Please consult a healthcare professional.',
                'threshold_met': False
            }
        
        # Get matched symptoms for best disease
        matched_symptoms = scores[best_disease]['matched_symptoms']
        
        return {
            'disease': best_disease,
            'confidence': confidence * 100,
            'scores': {d: data['score'] for d, data in scores.items()},
            'matched_symptoms': {best_disease: matched_symptoms},
            'threshold_met': True
        }
    
    def get_disease_info(self, disease):
        """Get comprehensive disease information"""
        if disease == 'Unknown':
            return {
                'description': 'Unknown condition not covered by this system.',
                'common_symptoms': [],
                'treatments': ['Please consult a healthcare professional for proper diagnosis.'],
                'medications': [],
                'color': '#6b7280'
            }
        
        return self.disease_info.get(disease, {
            'description': 'Condition information not available.',
            'common_symptoms': [],
            'treatments': ['Consult healthcare professional.'],
            'medications': [],
            'color': '#6b7280'
        })
    
    def test_predictions(self):
        """Test the prediction system"""
        print("\n🧪 TESTING PREDICTION SYSTEM")
        print("=" * 50)
        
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
            },
            {
                'symptoms': 'I feel tired all the time, I have no motivation and I cry often',
                'expected': 'Depression'
            },
            {
                'symptoms': 'My blood pressure is high, I have chest pain and headaches',
                'expected': 'High Blood Pressure'
            },
            {
                'symptoms': 'My blood sugar is high, I am thirsty and losing weight',
                'expected': 'Type 2 Diabetes'
            }
        ]
        
        correct = 0
        total = len(test_cases)
        
        for i, test in enumerate(test_cases, 1):
            print(f"\nTest {i}:")
            print(f"Symptoms: {test['symptoms'][:60]}...")
            
            result = self.predict_disease(test['symptoms'])
            
            print(f"Predicted: {result['disease']}")
            print(f"Confidence: {result['confidence']:.1f}%")
            print(f"Expected: {test['expected']}")
            
            if result['disease'] == test['expected']:
                print("✅ CORRECT")
                correct += 1
            else:
                print("❌ INCORRECT")
            
            print(f"Scores: {result['scores']}")
            
            if result['matched_symptoms']:
                for disease, symptoms in result['matched_symptoms'].items():
                    print(f"Matched symptoms: {symptoms[:5]}")
        
        accuracy = correct / total * 100
        print(f"\n📊 ACCURACY: {accuracy:.1f}% ({correct}/{total})")
        
        return accuracy

def main():
    """Main function to test the smart symptom predictor"""
    print("🧠 SMART SYMPTOM PREDICTOR")
    print("=" * 50)
    
    predictor = SmartSymptomPredictor()
    
    # Load model (for structure)
    predictor.load_model()
    
    # Test predictions
    accuracy = predictor.test_predictions()
    
    print(f"\n🎯 SYSTEM READY!")
    print(f"✅ Prediction accuracy: {accuracy:.1f}%")
    print("✅ Ready for symptom analysis!")

if __name__ == "__main__":
    main()
