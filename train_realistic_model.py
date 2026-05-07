#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Train Realistic Model - Using Original Dataset
=========================================

This creates a symptom prediction model using actual
drug review data with realistic symptom patterns.
"""

import pandas as pd
import numpy as np
import pickle
import re
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.preprocessing import LabelEncoder
import xgboost as xgb
from sklearn.metrics import accuracy_score, classification_report
from sklearn.model_selection import train_test_split
import warnings
warnings.filterwarnings('ignore')

class RealisticModelTrainer:
    """
    Train model using realistic symptom data from original dataset
    """
    
    def __init__(self):
        self.model = None
        self.vectorizer = None
        self.label_encoder = None
        
        # Real symptom patterns based on medical knowledge
        self.symptom_mapping = {
            'Depression': [
                "I feel sad and hopeless all the time",
                "I have no energy and feel exhausted",
                "I can't sleep properly at night",
                "I've lost interest in activities I used to enjoy",
                "I have trouble concentrating and making decisions",
                "I feel worthless and guilty",
                "I've been crying a lot lately",
                "My appetite has changed and I've lost weight",
                "I feel anxious and nervous all the time",
                "I think about suicide and want to harm myself"
            ],
            'High Blood Pressure': [
                "I have severe headaches that won't go away",
                "I feel dizzy and lightheaded when I stand up",
                "I have chest pain and tightness in my chest",
                "I get short of breath easily",
                "My vision is blurry and I see spots",
                "I have nosebleeds frequently",
                "I feel tired and weak all the time",
                "My face gets flushed and red",
                "I can feel my heart racing and pounding",
                "The doctor said my blood pressure is high"
            ],
            'Type 2 Diabetes': [
                "I have to urinate frequently, especially at night",
                "I'm always thirsty and can't get enough water",
                "I feel hungry all the time even after eating",
                "I've been losing weight without trying",
                "I feel tired and weak all the time",
                "My vision is blurry and I have trouble seeing",
                "Cuts and sores take forever to heal",
                "I have numbness and tingling in my hands and feet",
                "I have frequent infections that don't heal well",
                "The doctor said my blood sugar is too high"
            ]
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
    
    def load_original_data(self):
        """Load original drug review data"""
        print("📁 Loading original dataset...")
        
        try:
            train_df = pd.read_csv('balancedTrain_data.csv')
            test_df = pd.read_csv('balancedTest_data.csv')
            
            # Combine data
            df = pd.concat([train_df, test_df], ignore_index=True)
            print(f"✅ Loaded {len(df)} records")
            print(df['condition'].value_counts())
            
            return df
            
        except Exception as e:
            print(f"❌ Error loading data: {e}")
            return None
    
    def create_symptom_dataset(self):
        """Create symptom dataset from original data + realistic samples"""
        print("🔧 Creating symptom dataset...")
        
        # Load original data
        original_df = self.load_original_data()
        if original_df is None:
            return None
        
        # Create symptom training samples
        symptom_samples = []
        
        # Add realistic symptom samples
        for disease, symptoms in self.symptom_mapping.items():
            for symptom in symptoms:
                # Create variations
                variations = [
                    symptom,
                    f"I've been experiencing {symptom.lower()}",
                    f"My main complaint is {symptom.lower()}",
                    f"Doctor, I have {symptom.lower()}",
                    f"{symptom} is affecting my daily life",
                    f"I'm concerned about {symptom.lower()}"
                ]
                
                for var in variations:
                    symptom_samples.append({
                        'text': var,
                        'condition': disease
                    })
        
        # Add some original review data (processed)
        for _, row in original_df.sample(min(50, len(original_df))).iterrows():
            symptom_samples.append({
                'text': row['review'],
                'condition': row['condition']
            })
        
        # Add unknown samples
        unknown_samples = [
            "I have stomach pain and fever",
            "I feel nauseous and vomited",
            "I have a skin rash",
            "I have back pain",
            "I have a sore throat",
            "I have diarrhea and cramps",
            "I have constipation",
            "I have a headache only",
            "I feel dizzy from standing up too fast",
            "I have muscle pain after exercise"
        ]
        
        for sample in unknown_samples:
            symptom_samples.append({
                'text': sample,
                'condition': 'Unknown'
            })
        
        df = pd.DataFrame(symptom_samples)
        print(f"✅ Created {len(df)} symptom samples")
        print(df['condition'].value_counts())
        
        return df
    
    def train_model(self, df):
        """Train the symptom prediction model"""
        print("🤖 Training symptom prediction model...")
        
        # Prepare features
        X = df['text']
        y = df['condition']
        
        # Create TF-IDF vectorizer
        self.vectorizer = TfidfVectorizer(
            max_features=2000,
            ngram_range=(1, 2),
            stop_words='english',
            lowercase=True,
            min_df=2,
            max_df=0.9
        )
        
        # Vectorize
        X_vectorized = self.vectorizer.fit_transform(X)
        print(f"✅ Feature matrix shape: {X_vectorized.shape}")
        
        # Encode labels
        self.label_encoder = LabelEncoder()
        y_encoded = self.label_encoder.fit_transform(y)
        
        print(f"✅ Classes: {self.label_encoder.classes_}")
        
        # Split data
        X_train, X_test, y_train, y_test = train_test_split(
            X_vectorized, y_encoded, test_size=0.2, random_state=42, stratify=y_encoded
        )
        
        # Train XGBoost model
        self.model = xgb.XGBClassifier(
            n_estimators=150,
            max_depth=4,
            learning_rate=0.1,
            random_state=42,
            subsample=0.8,
            colsample_bytree=0.8
        )
        
        self.model.fit(X_train, y_train)
        
        # Evaluate
        y_pred = self.model.predict(X_test)
        accuracy = accuracy_score(y_test, y_pred)
        
        print(f"✅ Test accuracy: {accuracy:.4f}")
        
        # Detailed report
        print("\n📊 Classification Report:")
        y_pred_labels = self.label_encoder.inverse_transform(y_pred)
        y_test_labels = self.label_encoder.inverse_transform(y_test)
        print(classification_report(y_test_labels, y_pred_labels))
        
        return accuracy
    
    def predict_disease(self, symptoms, confidence_threshold=0.4):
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
    
    def save_model(self, model_path='realistic_symptom_model.pkl'):
        """Save trained model"""
        print("💾 Saving realistic model...")
        
        model_data = {
            'model': self.model,
            'vectorizer': self.vectorizer,
            'label_encoder': self.label_encoder,
            'disease_info': self.disease_info
        }
        
        with open(model_path, 'wb') as f:
            pickle.dump(model_data, f)
        
        print(f"✅ Model saved as {model_path}")
    
    def test_model(self):
        """Test the trained model"""
        print("\n🧪 Testing trained model...")
        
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
            
            print("Probabilities:")
            for disease, prob in result['probabilities'].items():
                print(f"  {disease}: {prob:.1f}%")
        
        accuracy = correct / total * 100
        print(f"\n📊 ACCURACY: {accuracy:.1f}% ({correct}/{total})")
        
        return accuracy

def main():
    """Main training function"""
    print("🎯 REALISTIC SYMPTOM MODEL TRAINING")
    print("=" * 50)
    
    trainer = RealisticModelTrainer()
    
    # Create dataset
    df = trainer.create_symptom_dataset()
    if df is None:
        print("❌ Failed to create dataset")
        return
    
    # Train model
    accuracy = trainer.train_model(df)
    
    # Test model
    test_accuracy = trainer.test_model()
    
    # Save model
    trainer.save_model()
    
    print(f"\n🎉 TRAINING COMPLETE!")
    print(f"✅ Model accuracy: {accuracy:.4f}")
    print(f"✅ Test accuracy: {test_accuracy:.1f}%")
    print("✅ Model saved as: realistic_symptom_model.pkl")
    print("✅ Ready for symptom prediction!")

if __name__ == "__main__":
    main()
