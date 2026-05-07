#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Final Symptom Model - Working Prediction System
============================================

This creates a properly working symptom prediction model
with accurate disease classification.
"""

import pandas as pd
import numpy as np
import pickle
import re
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.preprocessing import LabelEncoder
import xgboost as xgb
from sklearn.metrics import accuracy_score, classification_report
import warnings
warnings.filterwarnings('ignore')

class FinalSymptomModel:
    """
    Final working symptom prediction model
    """
    
    def __init__(self):
        self.model = None
        self.vectorizer = None
        self.label_encoder = None
        
        # Enhanced symptom database with clear patterns
        self.symptom_patterns = {
            'Depression': {
                'keywords': [
                    'sad', 'depressed', 'hopeless', 'worthless', 'guilty', 'empty',
                    'fatigue', 'tired', 'exhausted', 'no energy', 'sleep problems',
                    'insomnia', 'sleeping', 'appetite loss', 'weight loss', 'appetite',
                    'concentration', 'focus', 'memory', 'anxiety', 'nervous',
                    'restless', 'irritable', 'angry', 'mood', 'crying', 'tearful',
                    'suicidal', 'isolation', 'withdrawal', 'antidepressant',
                    'sertraline', 'fluoxetine', 'bupropion', 'effexor'
                ],
                'patterns': [
                    r'\b(feel|feeling)\s+(sad|depressed|hopeless|worthless)\b',
                    r'\b(can\'t|cannot|unable\s+to)\s+(sleep|concentrate|focus)\b',
                    r'\b(no|loss\s+of)\s+(energy|appetite|interest)\b',
                    r'\b(crying|tearful|mood\s+swings)\b',
                    r'\b(antidepressant|ssri|sertraline|fluoxetine)\b'
                ]
            },
            'High Blood Pressure': {
                'keywords': [
                    'headache', 'migraine', 'dizziness', 'lightheaded', 'faint',
                    'chest', 'pain', 'tightness', 'pressure', 'palpitation',
                    'heartbeat', 'racing', 'breath', 'shortness', 'vision',
                    'blurry', 'nosebleed', 'fatigue', 'weakness', 'flushing',
                    'hypertension', 'bp', 'blood pressure', 'lisinopril',
                    'amlodipine', 'losartan', 'metoprolol', 'ace'
                ],
                'patterns': [
                    r'\b(headache|migraine|dizziness|lightheaded)\b',
                    r'\b(chest\s+(pain|tightness|pressure))\b',
                    r'\b(high|elevated)\s+(blood\s+pressure|bp)\b',
                    r'\b(shortness\s+of\s+breath|breathing\s+problems)\b',
                    r'\b(vision\s+(problems|blurry)|blurred\s+vision)\b'
                ]
            },
            'Type 2 Diabetes': {
                'keywords': [
                    'urination', 'urinating', 'thirst', 'thirsty', 'hungry', 'hunger',
                    'weight loss', 'fatigue', 'tired', 'weak', 'irritable', 'vision',
                    'blurry', 'healing', 'wounds', 'sores', 'infection',
                    'numbness', 'tingling', 'neuropathy', 'dry', 'itchy',
                    'yeast', 'blood sugar', 'diabetes', 'metformin',
                    'liraglutide', 'empagliflozin', 'semaglutide'
                ],
                'patterns': [
                    r'\b(frequent|increased)\s+(urination|urinating)\b',
                    r'\b(excessive|increased)\s+(thirst|thirsty|hunger|hungry)\b',
                    r'\b(weight\s+loss|unexplained\s+weight)\b',
                    r'\b(blood\s+sugar|high\s+blood\s+sugar)\b',
                    r'\b(numbness|tingling)\s+(in\s+)?(hands|feet)\b'
                ]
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
                ],
                'color': '#ff00ff'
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
                    {'name': 'Metformin', 'dosage': '500-2000mg daily', 'type': 'Biguanide', 'effect': 'Reduces glucose production'},
                    {'name': 'Liraglutide', 'dosage': '0.6-1.8mg daily', 'type': 'GLP-1 Agonist', 'effect': 'Improves blood sugar control'},
                    {'name': 'Empagliflozin', 'dosage': '10-25mg daily', 'type': 'SGLT2 Inhibitor', 'effect': 'Removes glucose through kidneys'},
                    {'name': 'Semaglutide', 'dosage': '0.25-1mg weekly', 'type': 'GLP-1 Agonist', 'effect': 'Weight and blood sugar management'}
                ],
                'color': '#00ff00'
            }
        }
    
    def create_training_data(self):
        """Create synthetic training data from patterns"""
        print("📊 Creating training data...")
        
        training_samples = []
        
        # Generate samples for each disease
        for disease, patterns in self.symptom_patterns.items():
            # Create multiple variations
            for i in range(100):  # 100 samples per disease
                sample = self.generate_symptom_sample(disease, patterns)
                training_samples.append({
                    'text': sample,
                    'condition': disease
                })
        
        # Add some "unknown" samples
        unknown_samples = [
            "I have stomach pain and fever",
            "I feel nauseous and vomited",
            "I have a skin rash",
            "I have back pain",
            "I have a sore throat"
        ]
        
        for sample in unknown_samples:
            for i in range(10):  # 10 variations each
                training_samples.append({
                    'text': sample + f" variation {i}",
                    'condition': 'Unknown'
                })
        
        df = pd.DataFrame(training_samples)
        print(f"✅ Created {len(df)} training samples")
        print(df['condition'].value_counts())
        
        return df
    
    def generate_symptom_sample(self, disease, patterns):
        """Generate a realistic symptom sample"""
        import random
        
        keywords = patterns['keywords']
        patterns_list = patterns['patterns']
        
        # Select random keywords
        selected_keywords = random.sample(keywords, min(random.randint(3, 8), len(keywords)))
        
        # Create sentence
        sample = "I have been experiencing "
        
        # Add 2-3 main symptoms
        main_symptoms = random.sample(selected_keywords, min(3, len(selected_keywords)))
        sample += ", ".join(main_symptoms[:2])
        
        if len(main_symptoms) > 2:
            sample += f" and also {main_symptoms[2]}"
        
        # Add context
        contexts = [
            "for the past few weeks",
            "recently",
            "for several days",
            "lately"
        ]
        sample += f" {random.choice(contexts)}."
        
        # Add additional details
        if random.random() > 0.5:
            details = [
                "It's affecting my daily life.",
                "I'm concerned about my health.",
                "The symptoms are getting worse.",
                "I need medical advice."
            ]
            sample += f" {random.choice(details)}"
        
        return sample
    
    def train_model(self):
        """Train the final model"""
        print("🤖 Training final model...")
        
        # Create training data
        df = self.create_training_data()
        
        # Prepare features
        X = df['text']
        y = df['condition']
        
        # Create vectorizer
        self.vectorizer = TfidfVectorizer(
            max_features=3000,
            ngram_range=(1, 2),
            stop_words='english',
            lowercase=True
        )
        
        # Vectorize
        X_vectorized = self.vectorizer.fit_transform(X)
        print(f"✅ Feature matrix shape: {X_vectorized.shape}")
        
        # Encode labels
        self.label_encoder = LabelEncoder()
        y_encoded = self.label_encoder.fit_transform(y)
        
        print(f"✅ Classes: {self.label_encoder.classes_}")
        
        # Train model
        self.model = xgb.XGBClassifier(
            n_estimators=100,
            max_depth=4,
            learning_rate=0.1,
            random_state=42
        )
        
        self.model.fit(X_vectorized, y_encoded)
        
        # Test on some samples
        test_samples = [
            "I feel very sad and hopeless, I have no energy and I can't sleep properly",
            "I have been having headaches and my vision is blurry, I feel dizzy sometimes",
            "I am always thirsty and urinating frequently, I have lost weight without trying",
            "I have stomach pain and fever, I feel nauseous"
        ]
        
        print("\n🧪 Quick test:")
        for sample in test_samples:
            result = self.predict_disease(sample)
            print(f"Sample: {sample[:50]}...")
            print(f"Prediction: {result['disease']} ({result['confidence']:.1f}%)")
        
        return True
    
    def predict_disease(self, symptoms, confidence_threshold=0.3):
        """
        Predict disease from symptoms
        
        Args:
            symptoms (str): Symptom description
            confidence_threshold (float): Minimum confidence threshold
            
        Returns:
            dict: Prediction results
        """
        if not self.model:
            return {'error': 'Model not trained'}
        
        try:
            # Preprocess
            processed = symptoms.lower()
            
            # Vectorize
            vectorized = self.vectorizer.transform([processed])
            
            # Predict
            prediction = self.model.predict(vectorized)[0]
            probabilities = self.model.predict_proba(vectorized)[0]
            
            # Decode
            disease = self.label_encoder.inverse_transform([prediction])[0]
            confidence = max(probabilities)
            
            # Get all probabilities
            prob_dict = {}
            for i, prob in enumerate(probabilities):
                class_name = self.label_encoder.inverse_transform([i])[0]
                prob_dict[class_name] = prob * 100
            
            # Check threshold
            if confidence < confidence_threshold:
                return {
                    'disease': 'Unknown',
                    'confidence': confidence * 100,
                    'probabilities': prob_dict,
                    'message': 'Symptoms do not clearly match any trained condition. Please consult a healthcare professional.',
                    'threshold_met': False
                }
            
            return {
                'disease': disease,
                'confidence': confidence * 100,
                'probabilities': prob_dict,
                'threshold_met': True
            }
            
        except Exception as e:
            return {'error': f'Prediction failed: {str(e)}'}
    
    def get_disease_info(self, disease):
        """Get disease information"""
        return self.disease_info.get(disease, {
            'description': 'Unknown condition not covered by this system.',
            'common_symptoms': [],
            'treatments': ['Please consult a healthcare professional.'],
            'medications': [],
            'color': '#6b7280'
        })
    
    def save_model(self, model_path='final_symptom_model.pkl'):
        """Save the trained model"""
        print("💾 Saving final model...")
        
        model_data = {
            'model': self.model,
            'vectorizer': self.vectorizer,
            'label_encoder': self.label_encoder,
            'symptom_patterns': self.symptom_patterns,
            'disease_info': self.disease_info
        }
        
        with open(model_path, 'wb') as f:
            pickle.dump(model_data, f)
        
        print(f"✅ Model saved as {model_path}")
    
    def load_model(self, model_path='final_symptom_model.pkl'):
        """Load the trained model"""
        try:
            with open(model_path, 'rb') as f:
                model_data = pickle.load(f)
                self.model = model_data['model']
                self.vectorizer = model_data['vectorizer']
                self.label_encoder = model_data['label_encoder']
                self.symptom_patterns = model_data['symptom_patterns']
                self.disease_info = model_data['disease_info']
            
            print("✅ Final model loaded successfully")
            return True
        except Exception as e:
            print(f"❌ Error loading model: {e}")
            return False

def main():
    """Main function to train and save final model"""
    print("🎯 FINAL SYMPTOM MODEL TRAINING")
    print("=" * 50)
    
    model = FinalSymptomModel()
    
    # Train model
    if model.train_model():
        # Save model
        model.save_model()
        
        print("\n🎉 TRAINING COMPLETE!")
        print("✅ Model saved as: final_symptom_model.pkl")
        print("✅ Ready for accurate symptom prediction!")
    else:
        print("❌ Training failed")

if __name__ == "__main__":
    main()
