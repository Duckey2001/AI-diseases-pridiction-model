#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Comprehensive Symptom Database
============================

Complete database of all known symptoms for the 3 supported diseases:
Depression, High Blood Pressure, Type 2 Diabetes
"""

class ComprehensiveSymptomDatabase:
    """
    Complete symptom database for medical AI system
    """
    
    def __init__(self):
        self.symptoms = {
            'Depression': {
                'category': 'Mental Health',
                'description': 'A mental health disorder characterized by persistent sadness and loss of interest',
                'symptoms': {
                    # Core Emotional Symptoms
                    'persistent_sadness': {
                        'name': 'Persistent Sadness',
                        'description': 'Feeling sad, empty, or hopeless most of the day',
                        'keywords': ['sad', 'sadness', 'depressed', 'hopeless', 'empty', 'down'],
                        'severity': 'high',
                        'duration': 'weeks_to_months'
                    },
                    'loss_of_interest': {
                        'name': 'Loss of Interest',
                        'description': 'Markedly diminished interest or pleasure in activities',
                        'keywords': ['no interest', 'loss of interest', 'anhedonia', 'no pleasure', 'can\'t enjoy'],
                        'severity': 'high',
                        'duration': 'weeks_to_months'
                    },
                    'feelings_of_worthlessness': {
                        'name': 'Feelings of Worthlessness',
                        'description': 'Inappropriate or excessive guilt',
                        'keywords': ['worthless', 'guilty', 'guilt', 'self-criticism', 'self-blame'],
                        'severity': 'high',
                        'duration': 'ongoing'
                    },
                    'irritability': {
                        'name': 'Irritability',
                        'description': 'Easily annoyed or frustrated',
                        'keywords': ['irritable', 'angry', 'frustrated', 'annoyed', 'short-tempered'],
                        'severity': 'moderate',
                        'duration': 'ongoing'
                    },
                    'anxiety': {
                        'name': 'Anxiety',
                        'description': 'Feeling nervous, worried, or on edge',
                        'keywords': ['anxious', 'nervous', 'worried', 'panic', 'restless'],
                        'severity': 'moderate',
                        'duration': 'ongoing'
                    },
                    
                    # Cognitive Symptoms
                    'difficulty_concentrating': {
                        'name': 'Difficulty Concentrating',
                        'description': 'Trouble focusing, making decisions, or remembering',
                        'keywords': ['can\'t concentrate', 'focus problems', 'memory issues', 'confusion', 'indecisive'],
                        'severity': 'moderate',
                        'duration': 'ongoing'
                    },
                    'indecision': {
                        'name': 'Indecisiveness',
                        'description': 'Difficulty making everyday decisions',
                        'keywords': ['indecisive', 'can\'t decide', 'decision making', 'uncertain'],
                        'severity': 'moderate',
                        'duration': 'ongoing'
                    },
                    
                    # Physical Symptoms
                    'fatigue': {
                        'name': 'Fatigue',
                        'description': 'Loss of energy and feeling tired',
                        'keywords': ['tired', 'fatigue', 'exhausted', 'no energy', 'lethargic', 'drained'],
                        'severity': 'high',
                        'duration': 'ongoing'
                    },
                    'sleep_disturbances': {
                        'name': 'Sleep Disturbances',
                        'description': 'Insomnia or sleeping too much',
                        'keywords': ['insomnia', 'can\'t sleep', 'sleeping too much', 'sleep problems', 'oversleeping'],
                        'severity': 'high',
                        'duration': 'ongoing'
                    },
                    'appetite_changes': {
                        'name': 'Appetite Changes',
                        'description': 'Significant weight loss or gain, appetite changes',
                        'keywords': ['appetite loss', 'no appetite', 'weight loss', 'weight gain', 'overeating'],
                        'severity': 'moderate',
                        'duration': 'ongoing'
                    },
                    'psychomotor_changes': {
                        'name': 'Psychomotor Changes',
                        'description': 'Slowed movements or agitation',
                        'keywords': ['slow movements', 'restlessness', 'agitation', 'psychomotor'],
                        'severity': 'moderate',
                        'duration': 'ongoing'
                    },
                    
                    # Severe Symptoms
                    'suicidal_thoughts': {
                        'name': 'Suicidal Thoughts',
                        'description': 'Thoughts of death or suicide',
                        'keywords': ['suicidal', 'self-harm', 'death thoughts', 'ending life', 'suicide'],
                        'severity': 'critical',
                        'duration': 'ongoing'
                    },
                    'social_withdrawal': {
                        'name': 'Social Withdrawal',
                        'description': 'Avoiding social interactions and isolation',
                        'keywords': ['isolation', 'withdrawal', 'avoiding people', 'social anxiety', 'alone'],
                        'severity': 'moderate',
                        'duration': 'ongoing'
                    },
                    'crying_spells': {
                        'name': 'Crying Spells',
                        'description': 'Frequent or unexplained crying',
                        'keywords': ['crying', 'tearful', 'weeping', 'tears', 'emotional'],
                        'severity': 'moderate',
                        'duration': 'ongoing'
                    }
                },
                'medications': [
                    {'name': 'Sertraline', 'dosage': '50-200mg daily', 'type': 'SSRI', 'effect': 'Improves mood and energy'},
                    {'name': 'Fluoxetine', 'dosage': '20-60mg daily', 'type': 'SSRI', 'effect': 'Reduces depressive symptoms'},
                    {'name': 'Venlafaxine', 'dosage': '75-225mg daily', 'type': 'SNRI', 'effect': 'Dual action on serotonin and norepinephrine'},
                    {'name': 'Bupropion', 'dosage': '150-300mg daily', 'type': 'NDRI', 'effect': 'Increases dopamine and norepinephrine'}
                ],
                'color': '#ff00ff'
            },
            
            'High Blood Pressure': {
                'category': 'Cardiovascular',
                'description': 'A cardiovascular condition where blood pressure is consistently elevated',
                'symptoms': {
                    # Head and Brain Symptoms
                    'headaches': {
                        'name': 'Headaches',
                        'description': 'Frequent or severe headaches',
                        'keywords': ['headache', 'migraine', 'head pain', 'pressure in head', 'throbbing'],
                        'severity': 'moderate',
                        'duration': 'ongoing'
                    },
                    'dizziness': {
                        'name': 'Dizziness',
                        'description': 'Feeling lightheaded or dizzy',
                        'keywords': ['dizzy', 'lightheaded', 'vertigo', 'spinning', 'unsteady'],
                        'severity': 'moderate',
                        'duration': 'ongoing'
                    },
                    'vision_changes': {
                        'name': 'Vision Changes',
                        'description': 'Blurred or double vision',
                        'keywords': ['blurry vision', 'double vision', 'vision problems', 'seeing spots', 'floaters'],
                        'severity': 'moderate',
                        'duration': 'ongoing'
                    },
                    
                    # Chest and Heart Symptoms
                    'chest_pain': {
                        'name': 'Chest Pain',
                        'description': 'Pain, tightness, or pressure in chest',
                        'keywords': ['chest pain', 'chest tightness', 'chest pressure', 'squeezing', 'crushing'],
                        'severity': 'high',
                        'duration': 'ongoing'
                    },
                    'heart_palpitations': {
                        'name': 'Heart Palpitations',
                        'description': 'Racing, pounding, or irregular heartbeat',
                        'keywords': ['palpitations', 'racing heart', 'pounding heart', 'irregular heartbeat', 'skipped beats'],
                        'severity': 'moderate',
                        'duration': 'ongoing'
                    },
                    'shortness_of_breath': {
                        'name': 'Shortness of Breath',
                        'description': 'Difficulty breathing or feeling breathless',
                        'keywords': ['shortness of breath', 'breathless', 'can\'t breathe', 'difficulty breathing', 'winded'],
                        'severity': 'moderate',
                        'duration': 'ongoing'
                    },
                    
                    # Other Physical Symptoms
                    'nosebleeds': {
                        'name': 'Nosebleeds',
                        'description': 'Frequent or unexplained nosebleeds',
                        'keywords': ['nosebleed', 'nose bleeding', 'bloody nose', 'nasal bleeding'],
                        'severity': 'mild',
                        'duration': 'ongoing'
                    },
                    'facial_flushing': {
                        'name': 'Facial Flushing',
                        'description': 'Redness or warmth in face',
                        'keywords': ['flushing', 'red face', 'facial redness', 'warm face', 'blushing'],
                        'severity': 'mild',
                        'duration': 'ongoing'
                    },
                    'fatigue': {
                        'name': 'Fatigue',
                        'description': 'Feeling tired or lacking energy',
                        'keywords': ['tired', 'fatigue', 'exhausted', 'no energy', 'lethargic'],
                        'severity': 'moderate',
                        'duration': 'ongoing'
                    },
                    'swelling': {
                        'name': 'Swelling',
                        'description': 'Swelling in legs, ankles, or hands',
                        'keywords': ['swelling', 'edema', 'fluid retention', 'puffy', 'swollen'],
                        'severity': 'moderate',
                        'duration': 'ongoing'
                    },
                    
                    # Severe Symptoms
                    'severe_headache': {
                        'name': 'Severe Headache',
                        'description': 'Worst headache of your life',
                        'keywords': ['worst headache', 'severe headache', 'thunderclap headache', 'explosive headache'],
                        'severity': 'critical',
                        'duration': 'acute'
                    },
                    'difficulty_speaking': {
                        'name': 'Difficulty Speaking',
                        'description': 'Slurred speech or confusion',
                        'keywords': ['slurred speech', 'difficulty speaking', 'confusion', 'trouble talking'],
                        'severity': 'high',
                        'duration': 'acute'
                    }
                },
                'medications': [
                    {'name': 'Lisinopril', 'dosage': '10-40mg daily', 'type': 'ACE Inhibitor', 'effect': 'Relaxes blood vessels'},
                    {'name': 'Amlodipine', 'dosage': '5-10mg daily', 'type': 'Calcium Channel Blocker', 'effect': 'Relaxes blood vessels'},
                    {'name': 'Losartan', 'dosage': '25-100mg daily', 'type': 'ARB', 'effect': 'Blocks angiotensin receptors'},
                    {'name': 'Metoprolol', 'dosage': '25-200mg daily', 'type': 'Beta Blocker', 'effect': 'Reduces heart rate and blood pressure'}
                ],
                'color': '#00ffff'
            },
            
            'Type 2 Diabetes': {
                'category': 'Metabolic',
                'description': 'A metabolic disorder characterized by high blood sugar levels',
                'symptoms': {
                    # Urinary Symptoms
                    'frequent_urination': {
                        'name': 'Frequent Urination',
                        'description': 'Needing to urinate more often than usual',
                        'keywords': ['frequent urination', 'urinating often', 'night urination', 'increased urination', 'bathroom often'],
                        'severity': 'moderate',
                        'duration': 'ongoing'
                    },
                    'excessive_thirst': {
                        'name': 'Excessive Thirst',
                        'description': 'Feeling very thirsty and drinking more fluids',
                        'keywords': ['thirsty', 'excessive thirst', 'can\'t get enough water', 'drinking a lot', 'dry mouth'],
                        'severity': 'moderate',
                        'duration': 'ongoing'
                    },
                    
                    # Hunger and Weight Symptoms
                    'extreme_hunger': {
                        'name': 'Extreme Hunger',
                        'description': 'Feeling hungry even after eating',
                        'keywords': ['extreme hunger', 'always hungry', 'increased hunger', 'excessive hunger', 'can\'t get full'],
                        'severity': 'moderate',
                        'duration': 'ongoing'
                    },
                    'unexplained_weight_loss': {
                        'name': 'Unexplained Weight Loss',
                        'description': 'Losing weight without trying',
                        'keywords': ['weight loss', 'unexplained weight loss', 'losing weight', 'weight dropping', 'slimming'],
                        'severity': 'moderate',
                        'duration': 'ongoing'
                    },
                    
                    # Energy and Fatigue Symptoms
                    'fatigue': {
                        'name': 'Fatigue',
                        'description': 'Feeling tired and lacking energy',
                        'keywords': ['tired', 'fatigue', 'exhausted', 'no energy', 'lethargic', 'weak'],
                        'severity': 'moderate',
                        'duration': 'ongoing'
                    },
                    'irritability': {
                        'name': 'Irritability',
                        'description': 'Easily annoyed or frustrated',
                        'keywords': ['irritable', 'angry', 'frustrated', 'annoyed', 'short-tempered'],
                        'severity': 'mild',
                        'duration': 'ongoing'
                    },
                    
                    # Vision Symptoms
                    'blurred_vision': {
                        'name': 'Blurred Vision',
                        'description': 'Difficulty seeing clearly',
                        'keywords': ['blurry vision', 'vision problems', 'trouble seeing', 'poor vision', 'unclear vision'],
                        'severity': 'moderate',
                        'duration': 'ongoing'
                    },
                    
                    # Healing Symptoms
                    'slow_healing': {
                        'name': 'Slow Healing',
                        'description': 'Cuts, sores, or wounds healing slowly',
                        'keywords': ['slow healing', 'wounds not healing', 'sores not healing', 'infections', 'poor healing'],
                        'severity': 'moderate',
                        'duration': 'ongoing'
                    },
                    'frequent_infections': {
                        'name': 'Frequent Infections',
                        'description': 'Getting sick more often than usual',
                        'keywords': ['frequent infections', 'recurrent infections', 'getting sick often', 'immune problems'],
                        'severity': 'moderate',
                        'duration': 'ongoing'
                    },
                    
                    # Neurological Symptoms
                    'numbness_tingling': {
                        'name': 'Numbness and Tingling',
                        'description': 'Numbness, burning, or tingling in hands or feet',
                        'keywords': ['numbness', 'tingling', 'burning', 'pins and needles', 'neuropathy'],
                        'severity': 'moderate',
                        'duration': 'ongoing'
                    },
                    'dry_skin': {
                        'name': 'Dry Skin',
                        'description': 'Unusually dry, itchy skin',
                        'keywords': ['dry skin', 'itchy skin', 'skin problems', 'rashes', 'dryness'],
                        'severity': 'mild',
                        'duration': 'ongoing'
                    },
                    'yeast_infections': {
                        'name': 'Yeast Infections',
                        'description': 'Frequent yeast infections',
                        'keywords': ['yeast infections', 'fungal infections', 'thrush', 'vaginal infections'],
                        'severity': 'mild',
                        'duration': 'ongoing'
                    },
                    
                    # Severe Symptoms
                    'diabetic_ketoacidosis': {
                        'name': 'Diabetic Ketoacidosis',
                        'description': 'Life-threatening complication with high blood sugar',
                        'keywords': ['ketoacidosis', 'fruity breath', 'nausea vomiting', 'confusion', 'high blood sugar emergency'],
                        'severity': 'critical',
                        'duration': 'acute'
                    }
                },
                'medications': [
                    {'name': 'Metformin', 'dosage': '500-2000mg daily', 'type': 'Biguanide', 'effect': 'Reduces glucose production'},
                    {'name': 'Liraglutide', 'dosage': '0.6-1.8mg daily', 'type': 'GLP-1 Agonist', 'effect': 'Improves blood sugar control'},
                    {'name': 'Empagliflozin', 'dosage': '10-25mg daily', 'type': 'SGLT2 Inhibitor', 'effect': 'Removes glucose through kidneys'},
                    {'name': 'Semaglutide', 'dosage': '0.25-1mg weekly', 'type': 'GLP-1 Agonist', 'effect': 'Weight and blood sugar management'}
                ],
                'color': '#00ff00'
            }
        }
    
    def get_all_symptoms(self):
        """Get all symptoms across all diseases"""
        all_symptoms = {}
        
        for disease, data in self.symptoms.items():
            all_symptoms[disease] = {
                'category': data['category'],
                'description': data['description'],
                'symptoms': data['symptoms'],
                'medications': data['medications'],
                'color': data['color']
            }
        
        return all_symptoms
    
    def get_symptoms_by_keyword(self, keyword):
        """Find symptoms matching a keyword"""
        matching_symptoms = {}
        
        keyword_lower = keyword.lower()
        
        for disease, data in self.symptoms.items():
            disease_matches = []
            
            for symptom_key, symptom_data in data['symptoms'].items():
                # Check if keyword matches symptom name or keywords
                if (keyword_lower in symptom_data['name'].lower() or 
                    keyword_lower in symptom_data['description'].lower() or
                    any(keyword_lower in kw.lower() for kw in symptom_data['keywords'])):
                    
                    disease_matches.append({
                        'key': symptom_key,
                        'name': symptom_data['name'],
                        'description': symptom_data['description'],
                        'keywords': symptom_data['keywords'],
                        'severity': symptom_data['severity'],
                        'duration': symptom_data['duration']
                    })
            
            if disease_matches:
                matching_symptoms[disease] = disease_matches
        
        return matching_symptoms
    
    def get_disease_info(self, disease):
        """Get complete information about a disease"""
        return self.symptoms.get(disease, None)
    
    def get_severity_levels(self):
        """Get severity level descriptions"""
        return {
            'mild': 'Minor symptoms that may not interfere with daily activities',
            'moderate': 'Symptoms that interfere with some daily activities',
            'high': 'Symptoms that significantly interfere with daily activities',
            'critical': 'Severe symptoms requiring immediate medical attention'
        }
    
    def get_duration_descriptions(self):
        """Get duration descriptions"""
        return {
            'acute': 'Sudden onset, lasting hours to days',
            'short_term': 'Lasting days to weeks',
            'ongoing': 'Lasting weeks to months',
            'chronic': 'Lasting months to years',
            'weeks_to_months': 'Developing over weeks to months'
        }
    
    def print_comprehensive_database(self):
        """Print the complete symptom database"""
        print("🏥 COMPREHENSIVE SYMPTOM DATABASE")
        print("=" * 60)
        
        all_symptoms = self.get_all_symptoms()
        
        for disease, data in all_symptoms.items():
            print(f"\n📋 {disease.upper()}")
            print(f"Category: {data['category']}")
            print(f"Description: {data['description']}")
            print(f"Color: {data['color']}")
            print(f"Symptoms: {len(data['symptoms'])}")
            print(f"Medications: {len(data['medications'])}")
            
            print("\n🩺 Detailed Symptoms:")
            for symptom_key, symptom_data in data['symptoms'].items():
                print(f"  • {symptom_data['name']} ({symptom_data['severity']})")
                print(f"    {symptom_data['description']}")
                print(f"    Keywords: {', '.join(symptom_data['keywords'][:5])}...")
            
            print(f"\n💊 Medications:")
            for med in data['medications']:
                print(f"  • {med['name']} - {med['type']}")
                print(f"    Dosage: {med['dosage']}")
                print(f"    Effect: {med['effect']}")
            
            print("\n" + "=" * 60)
    
    def export_database(self, filename='comprehensive_symptom_database.json'):
        """Export database to JSON file"""
        import json
        
        all_symptoms = self.get_all_symptoms()
        
        with open(filename, 'w') as f:
            json.dump(all_symptoms, f, indent=2)
        
        print(f"✅ Database exported to {filename}")

def main():
    """Main function to display comprehensive database"""
    db = ComprehensiveSymptomDatabase()
    
    # Print complete database
    db.print_comprehensive_database()
    
    # Export to JSON
    db.export_database()
    
    # Test keyword search
    print("\n🔍 KEYWORD SEARCH EXAMPLES:")
    print("=" * 40)
    
    test_keywords = ['headache', 'sad', 'thirsty', 'fatigue', 'numbness']
    
    for keyword in test_keywords:
        matches = db.get_symptoms_by_keyword(keyword)
        print(f"\nKeyword: '{keyword}'")
        for disease, symptoms in matches.items():
            print(f"  Found in {disease}: {len(symptoms)} symptoms")
            for symptom in symptoms:
                print(f"    • {symptom['name']}")

if __name__ == "__main__":
    main()
