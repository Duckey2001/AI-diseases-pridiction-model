#!/usr/bin/env python3
"""
╔═══════════════════════════════════════════════════════════════════╗
║           🔮 MEDICI-AI: The Digital Healing Oracle              ║
║        Ancient Wisdom meets Modern Medical Intelligence         ║
╚═══════════════════════════════════════════════════════════════════╝

A mystical API that deciphers the body's whispers through symptoms,
channeling ancient healing knowledge through modern algorithms.

═══════════════════════════════════════════════════════════════════
  🌟 API ENDPOINTS OF HEALING:
  ├── 🌐 /              → The Oracle's Sacred Interface
  ├── 🔮 /api/predict   → Channel a Diagnosis from Symptoms
  ├── 📜 /api/symptoms  → Reveal the Lexicon of Ailments
  ├── 🏥 /api/diseases  → Unlock the Codex of Maladies
  └── 💚 /api/health    → Check the Oracle's Vital Signs

═══════════════════════════════════════════════════════════════════
  🧬 WARNING: This oracle provides guidance, not replacement 
     for the wisdom of flesh-and-blood healers.
═══════════════════════════════════════════════════════════════════
"""

from flask import Flask, request, jsonify, render_template_string
from flask_cors import CORS
import re
import json
from datetime import datetime
from typing import Dict, List, Optional, Tuple
from dataclasses import dataclass, field
from functools import lru_cache
import hashlib

# Initialize the mystical healing vessel
app = Flask(__name__)
CORS(app)

# 🎨 Mystical Configuration
app.config['ORACLE_NAME'] = 'MEDICI-AI'
app.config['ORACLE_VERSION'] = '2.0.0'
app.config['ANCIENT_WISDOM_DATE'] = datetime.now().strftime('%Y-%m-%d')

# 🔮 Mystical Constants
EMOJIS = {
    'herb': '🌿',
    'crystal': '💎',
    'star': '⭐',
    'heart': '💚',
    'brain': '🧠',
    'shield': '🛡️',
    'scroll': '📜',
    'potion': '🧪',
    'caduceus': '⚕️',
    'eye': '🔮',
    'warning': '⚠️',
    'crown': '👑',
    'phoenix': '🦅',
    'lotus': '🪷',
    'moon': '🌙',
    'sun': '☀️',
    'balance': '⚖️',
}

# 🏥 The Ancient Codex of Maladies
# Each entry is a carefully preserved scroll of healing wisdom
CODEX_MALADIAE = {
    'Depression': {
        'realm': 'Mind & Spirit',
        'ancient_name': 'Melancholia Obscura',
        'humors_affected': ['Black Bile', 'Phlegm'],
        'elemental_imbalance': 'Earth ⊗ Water',
        'symptoms': [
            'fatigue', 'sleep problems', 'anxiety', 'depression', 'loss of appetite',
            'sadness', 'hopelessness', 'loss of interest', 'concentration problems',
            'weight changes', 'irritability', 'guilt', 'worthlessness'
        ],
        'treatments': [
            'SSRIs (Selective Serotonin Reuptake Inhibitors)',
            'SNRIs (Serotonin-Norepinephrine Reuptake Inhibitors)',
            'Cognitive Behavioral Therapy (CBT)',
            'Regular exercise and lifestyle changes',
            'Stress management techniques',
            'Social support groups'
        ],
        'medications': [
            {
                'name': 'Sertraline (Zoloft)', 
                'dosage': '50-200mg daily', 
                'type': 'SSRI',
                'common_side_effects': 'Nausea, insomnia, sexual dysfunction',
                'mystical_essence': f'{EMOJIS["lotus"]} Serenity Bloom'
            },
            {
                'name': 'Fluoxetine (Prozac)', 
                'dosage': '20-60mg daily', 
                'type': 'SSRI',
                'common_side_effects': 'Headache, nausea, anxiety',
                'mystical_essence': f'{EMOJIS["moon"]} Lunar Calm'
            },
            {
                'name': 'Venlafaxine (Effexor XR)', 
                'dosage': '75-225mg daily', 
                'type': 'SNRI',
                'common_side_effects': 'Dizziness, dry mouth, sweating',
                'mystical_essence': f'{EMOJIS["sun"]} Solar Radiance'
            },
            {
                'name': 'Bupropion (Wellbutrin)', 
                'dosage': '150-300mg daily', 
                'type': 'NDRI',
                'common_side_effects': 'Insomnia, dry mouth, headache',
                'mystical_essence': f'{EMOJIS["phoenix"]} Phoenix Rising'
            }
        ],
        'next_steps': [
            'Schedule appointment with psychiatrist',
            'Start therapy sessions (CBT recommended)',
            'Monitor mood changes daily',
            'Follow up in 4-6 weeks',
            'Consider lifestyle modifications'
        ],
        'emergency_signs': [
            'Suicidal thoughts',
            'Self-harm urges',
            'Severe mood swings',
            'Inability to care for self'
        ],
        'healing_crystal': 'Amethyst',
        'healing_herb': 'St. John\'s Wort',
        'mantra': 'Through darkness, I find my light'
    },
    'High Blood Pressure': {
        'realm': 'Heart & Vessels',
        'ancient_name': 'Hypertonia Sanguinis',
        'humors_affected': ['Blood', 'Yellow Bile'],
        'elemental_imbalance': 'Fire ⊗ Air',
        'symptoms': [
            'headache', 'dizziness', 'chest pain', 'shortness of breath', 
            'high blood pressure', 'vision problems', 'nosebleeds', 'fatigue',
            'swelling', 'heart palpitations', 'difficulty breathing'
        ],
        'treatments': [
            'ACE Inhibitors',
            'Beta Blockers',
            'Calcium Channel Blockers',
            'Lifestyle modifications (diet, exercise)',
            'Sodium restriction',
            'Regular monitoring'
        ],
        'medications': [
            {
                'name': 'Lisinopril (Zestril)', 
                'dosage': '10-40mg daily', 
                'type': 'ACE Inhibitor',
                'common_side_effects': 'Dry cough, dizziness, headache',
                'mystical_essence': f'{EMOJIS["heart"]} Heart\'s Ease'
            },
            {
                'name': 'Amlodipine (Norvasc)', 
                'dosage': '5-10mg daily', 
                'type': 'Calcium Channel Blocker',
                'common_side_effects': 'Swelling, dizziness, flushing',
                'mystical_essence': f'{EMOJIS["balance"]} Flow Harmonizer'
            },
            {
                'name': 'Losartan (Cozaar)', 
                'dosage': '25-100mg daily', 
                'type': 'ARB',
                'common_side_effects': 'Dizziness, hyperkalemia',
                'mystical_essence': f'{EMOJIS["shield"]} Guardian\'s Guard'
            },
            {
                'name': 'Metoprolol (Lopressor)', 
                'dosage': '25-200mg daily', 
                'type': 'Beta Blocker',
                'common_side_effects': 'Fatigue, cold hands, slow heartbeat',
                'mystical_essence': f'{EMOJIS["herb"]} Rhythm Keeper'
            }
        ],
        'next_steps': [
            'Monitor blood pressure daily',
            'Reduce sodium intake to <2,300mg/day',
            'Regular cardiovascular exercise (30 min/day)',
            'Follow up with cardiologist',
            'Weight management'
        ],
        'emergency_signs': [
            'Severe chest pain',
            'Severe headache',
            'Difficulty speaking',
            'Numbness/weakness on one side',
            'Vision changes'
        ],
        'healing_crystal': 'Bloodstone',
        'healing_herb': 'Hawthorn Berry',
        'mantra': 'My heart beats with calm strength'
    },
    'Type 2 Diabetes': {
        'realm': 'Metabolism & Essence',
        'ancient_name': 'Diabetes Mellitus',
        'humors_affected': ['Phlegm', 'Blood'],
        'elemental_imbalance': 'Water ⊗ Earth',
        'symptoms': [
            'frequent urination', 'blurred vision', 'fatigue', 'weight changes', 
            'numbness', 'increased thirst', 'slow healing', 'frequent infections',
            'dark skin patches', 'tingling in hands/feet'
        ],
        'treatments': [
            'Metformin therapy',
            'GLP-1 agonists',
            'SGLT2 inhibitors',
            'Dietary modifications and exercise',
            'Blood glucose monitoring',
            'Weight management'
        ],
        'medications': [
            {
                'name': 'Metformin (Glucophage)', 
                'dosage': '500-2000mg daily', 
                'type': 'Biguanide',
                'common_side_effects': 'GI upset, diarrhea, nausea',
                'mystical_essence': f'{EMOJIS["herb"]} Sugar Bane'
            },
            {
                'name': 'Liraglutide (Victoza)', 
                'dosage': '0.6-1.8mg daily', 
                'type': 'GLP-1 Agonist',
                'common_side_effects': 'Nausea, vomiting, pancreatitis risk',
                'mystical_essence': f'{EMOJIS["balance"]} Essence Balancer'
            },
            {
                'name': 'Empagliflozin (Jardiance)', 
                'dosage': '10-25mg daily', 
                'type': 'SGLT2 Inhibitor',
                'common_side_effects': 'UTI, genital infections, dehydration',
                'mystical_essence': f'{EMOJIS["lotus"]} Sweet Purge'
            },
            {
                'name': 'Semaglutide (Ozempic)', 
                'dosage': '0.25-1mg weekly', 
                'type': 'GLP-1 Agonist',
                'common_side_effects': 'Nausea, diarrhea, abdominal pain',
                'mystical_essence': f'{EMOJIS["crown"]} Metabolism Monarch'
            }
        ],
        'next_steps': [
            'Monitor blood glucose levels regularly',
            'Follow diabetic diet plan',
            'Regular physical activity (150 min/week)',
            'Regular follow-up with endocrinologist',
            'Foot care and regular check-ups'
        ],
        'emergency_signs': [
            'Very high blood sugar (>400)',
            'Confusion or difficulty speaking',
            'Loss of consciousness',
            'Severe dehydration',
            'Fruity-smelling breath'
        ],
        'healing_crystal': 'Citrine',
        'healing_herb': 'Cinnamon Bark',
        'mantra': 'Sweet balance flows through me'
    }
}

# 🧬 Mystical Data Structures
@dataclass
class OracleVision:
    """A mystical vision received from the healing oracle"""
    disease: str
    confidence: float
    matching_symptoms: List[str]
    ancient_wisdom: Dict
    vision_id: str
    timestamp: str = field(default_factory=lambda: datetime.now().isoformat())
    
    def to_mystical_response(self) -> Dict:
        """Transform the vision into a sacred response"""
        return {
            'predictedDisease': self.disease,
            'confidence': self.confidence,
            'matchingSymptoms': self.matching_symptoms,
            'ancientWisdom': {
                'realm': self.ancient_wisdom.get('realm', 'Unknown Realm'),
                'ancientName': self.ancient_wisdom.get('ancient_name', 'Unknown'),
                'elementalImbalance': self.ancient_wisdom.get('elemental_imbalance', 'Unknown'),
                'humorsAffected': self.ancient_wisdom.get('humors_affected', []),
                'healingCrystal': self.ancient_wisdom.get('healing_crystal', 'Clear Quartz'),
                'healingHerb': self.ancient_wisdom.get('healing_herb', 'Unknown Herb'),
                'mantra': self.ancient_wisdom.get('mantra', 'I am healing'),
            },
            'treatments': self.ancient_wisdom.get('treatments', []),
            'medications': self.ancient_wisdom.get('medications', []),
            'nextSteps': self.ancient_wisdom.get('next_steps', []),
            'emergencySigns': self.ancient_wisdom.get('emergency_signs', []),
            'oracleMetadata': {
                'visionId': self.vision_id,
                'consultationTime': self.timestamp,
                'oracleVersion': app.config['ORACLE_VERSION'],
            }
        }


class MysticalSymptomDecoder:
    """Deciphers the mystical language of bodily symptoms"""
    
    def __init__(self):
        self.codex = CODEX_MALADIAE
        self._symptom_cache = {}
        
    def extract_symptoms_from_text(self, text: str) -> List[str]:
        """Extract symptoms like finding herbs in a mystical garden"""
        if not text:
            return []
        
        # Create a unique hash for caching
        text_hash = hashlib.md5(text.lower().encode()).hexdigest()
        
        if text_hash in self._symptom_cache:
            return self._symptom_cache[text_hash]
        
        # Purify and divide the text into mystical tokens
        words = self._purify_text(text)
        found_symptoms = []
        
        # Search through each disease's symptom constellation
        for disease, data in self.codex.items():
            for symptom in data['symptoms']:
                # Mystical pattern matching
                if self._symptom_pattern_match(symptom, words):
                    found_symptoms.append(symptom)
        
        # Remove duplicates while preserving order
        unique_symptoms = list(dict.fromkeys(found_symptoms))
        
        # Cache the result
        self._symptom_cache[text_hash] = unique_symptoms
        return unique_symptoms
    
    def _purify_text(self, text: str) -> List[str]:
        """Purify and tokenize the text into sacred words"""
        # Remove punctuation and normalize
        purified = re.sub(r'[^\w\s]', ' ', text.lower())
        # Split into words and remove empty strings
        words = [w.strip() for w in purified.split() if w.strip()]
        return words
    
    def _symptom_pattern_match(self, symptom: str, words: List[str]) -> bool:
        """Match symptoms using mystical pattern recognition"""
        symptom_parts = symptom.split()
        
        # Direct match
        if symptom in ' '.join(words):
            return True
        
        # Partial match for multi-word symptoms
        if len(symptom_parts) > 1:
            # Check if all parts appear in sequence
            for i in range(len(words) - len(symptom_parts) + 1):
                if words[i:i+len(symptom_parts)] == symptom_parts:
                    return True
        
        # Single word matching
        for word in words:
            if word in symptom or symptom in word:
                return True
        
        return False
    
    def channel_diagnosis(self, 
                         symptoms: List[str], 
                         age_group: str = "", 
                         duration: str = "") -> OracleVision:
        """Channel a diagnosis through the mystical oracle"""
        
        if not symptoms:
            return None
        
        # Calculate mystical alignment scores
        disease_alignments = self._calculate_humoral_alignments(
            symptoms, age_group, duration
        )
        
        if not disease_alignments:
            return None
        
        # Find the strongest alignment
        best_disease, best_score = max(
            disease_alignments.items(), 
            key=lambda x: x[1]['alignment']
        )
        
        # Convert alignment to confidence percentage
        confidence = min(95, best_score['alignment'] * 100)
        
        # Generate a unique vision ID
        vision_id = hashlib.md5(
            f"{best_disease}{datetime.now().isoformat()}".encode()
        ).hexdigest()[:8]
        
        return OracleVision(
            disease=best_disease,
            confidence=confidence,
            matching_symptoms=best_score['matching_symptoms'],
            ancient_wisdom=best_score['data'],
            vision_id=vision_id
        )
    
    def _calculate_humoral_alignments(self, 
                                     symptoms: List[str], 
                                     age_group: str, 
                                     duration: str) -> Dict:
        """Calculate how symptoms align with each disease's humoral makeup"""
        
        alignments = {}
        
        for disease, data in self.codex.items():
            # Find which symptoms match this disease
            matching_symptoms = [s for s in symptoms if s in data['symptoms']]
            
            if not matching_symptoms:
                continue
            
            # Base alignment score
            base_score = len(matching_symptoms) / len(data['symptoms'])
            
            # Apply mystical modifiers based on age and duration
            alignment_score = self._apply_mystical_modifiers(
                base_score, disease, age_group, duration
            )
            
            alignments[disease] = {
                'alignment': alignment_score,
                'matching_symptoms': matching_symptoms,
                'data': data
            }
        
        return alignments
    
    def _apply_mystical_modifiers(self, 
                                  base_score: float, 
                                  disease: str, 
                                  age_group: str, 
                                  duration: str) -> float:
        """Apply mystical modifiers based on patient characteristics"""
        
        score = base_score
        
        # Age-based mystical affinities
        if disease == 'Type 2 Diabetes' and age_group in ['46-60', '60+']:
            score *= 1.2  # The sweetness of age
        elif disease == 'High Blood Pressure' and age_group in ['46-60', '60+']:
            score *= 1.15  # The pressure of time
        elif disease == 'Depression' and age_group in ['18-30', '31-45']:
            score *= 1.1   # The shadow of youth
        
        # Duration-based modifiers
        if duration in ['3+ months', '1-3-months']:
            score *= 1.1   # The weight of persistence
        
        return min(score, 0.95)  # Cap at 95% alignment


# Initialize the mystical decoder
oracle_decoder = MysticalSymptomDecoder()


# 🌐 Sacred Routes of the Healing Oracle
@app.route('/')
def home():
    """The Oracle's Sacred Interface - Gateway to Healing Wisdom"""
    try:
        with open('symptom_based_interface.html', 'r', encoding='utf-8') as f:
            return f.read()
    except FileNotFoundError:
        # If the HTML file doesn't exist, serve a built-in mystical interface
        return render_template_string('''
        <!DOCTYPE html>
        <html>
        <head>
            <title>{{ config.ORACLE_NAME }} - The Healing Oracle</title>
            <style>
                body {
                    background: linear-gradient(135deg, #1a1a2e 0%, #16213e 100%);
                    color: #e0e0e0;
                    font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
                    min-height: 100vh;
                    display: flex;
                    justify-content: center;
                    align-items: center;
                    margin: 0;
                    padding: 20px;
                }
                .oracle-container {
                    background: rgba(255, 255, 255, 0.1);
                    backdrop-filter: blur(10px);
                    border-radius: 20px;
                    padding: 40px;
                    max-width: 600px;
                    text-align: center;
                    box-shadow: 0 8px 32px rgba(0, 0, 0, 0.3);
                }
                h1 {
                    font-size: 2.5em;
                    margin-bottom: 10px;
                }
                .subtitle {
                    color: #a0a0a0;
                    margin-bottom: 30px;
                }
                .api-links {
                    display: grid;
                    grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
                    gap: 15px;
                    margin-top: 30px;
                }
                .api-link {
                    background: rgba(255, 255, 255, 0.1);
                    border: 1px solid rgba(255, 255, 255, 0.2);
                    border-radius: 10px;
                    padding: 15px;
                    color: #e0e0e0;
                    text-decoration: none;
                    transition: all 0.3s;
                }
                .api-link:hover {
                    background: rgba(255, 255, 255, 0.2);
                    transform: translateY(-2px);
                }
                .warning {
                    margin-top: 30px;
                    padding: 15px;
                    background: rgba(255, 193, 7, 0.1);
                    border-left: 4px solid #ffc107;
                    border-radius: 5px;
                    text-align: left;
                }
            </style>
        </head>
        <body>
            <div class="oracle-container">
                <h1>🔮 {{ config.ORACLE_NAME }}</h1>
                <p class="subtitle">The Digital Healing Oracle</p>
                <p>Channel your symptoms through our mystical API to receive ancient healing wisdom</p>
                
                <div class="api-links">
                    <a href="/api/predict" class="api-link">
                        <div>🔮 Channel Diagnosis</div>
                        <small>POST /api/predict</small>
                    </a>
                    <a href="/api/symptoms" class="api-link">
                        <div>📜 Symptom Lexicon</div>
                        <small>GET /api/symptoms</small>
                    </a>
                    <a href="/api/diseases" class="api-link">
                        <div>🏥 Malady Codex</div>
                        <small>GET /api/diseases</small>
                    </a>
                    <a href="/api/health" class="api-link">
                        <div>💚 Oracle Vital Signs</div>
                        <small>GET /api/health</small>
                    </a>
                </div>
                
                <div class="warning">
                    {{ EMOJIS['warning'] }} <strong>Sacred Disclaimer:</strong> 
                    This oracle provides mystical guidance only. Always consult 
                    flesh-and-blood healers for serious ailments.
                </div>
            </div>
        </body>
        </html>
        ''', EMOJIS=EMOJIS)


@app.route('/api/predict', methods=['POST'])
def predict():
    """ Channel a diagnosis from the mystical ether"""
    try:
        # Receive the seeker's query
        data = request.json
        custom_symptoms = data.get('customSymptoms', '')
        age_group = data.get('ageGroup', '')
        duration = data.get('duration', '')
        
        if not custom_symptoms:
            return jsonify({
                'error': 'The oracle cannot divine without hearing your symptoms',
                'mysticalGuidance': 'Please describe what ails you'
            }), 400
        
        # Decode the mystical symptoms
        extracted_symptoms = oracle_decoder.extract_symptoms_from_text(custom_symptoms)
        
        if not extracted_symptoms:
            return jsonify({
                'error': 'The oracle cannot recognize these symptoms',
                'mysticalGuidance': 'Please describe your ailments more clearly'
            }), 400
        
        # Channel the diagnosis
        vision = oracle_decoder.channel_diagnosis(extracted_symptoms, age_group, duration)
        
        if not vision:
            return jsonify({
                'error': 'The mystical patterns are unclear',
                'mysticalGuidance': 'The oracle needs more specific symptoms to divine your condition'
            }), 400
        
        # Transform vision into mystical response
        response = vision.to_mystical_response()
        
        # Add mystical flourish
        response['oracleMessage'] = generate_mystical_message(
            vision.disease, 
            vision.confidence
        )
        
        return jsonify(response)
        
    except Exception as e:
        return jsonify({
            'error': f'The oracle\'s vision was clouded: {str(e)}',
            'mysticalGuidance': 'Please try your consultation again'
        }), 500


@app.route('/api/symptoms', methods=['GET'])
def get_symptoms():
    """📜 Reveal the sacred lexicon of all known symptoms"""
    all_symptoms = []
    for disease, data in CODEX_MALADIAE.items():
        all_symptoms.extend(data['symptoms'])
    
    return jsonify({
        'symptoms': sorted(list(set(all_symptoms))),
        'diseases': list(CODEX_MALADIAE.keys()),
        'oracleMessage': f'The oracle recognizes {len(set(all_symptoms))} mystical signs',
        'realms': list(set(data['realm'] for data in CODEX_MALADIAE.values())),
        'totalAilments': len(CODEX_MALADIAE)
    })


@app.route('/api/diseases', methods=['GET'])
def get_diseases():
    """🏥 Unlock the complete Codex Maladiae"""
    # Return the full codex with mystical metadata
    full_codex = {}
    for disease, data in CODEX_MALADIAE.items():
        full_codex[disease] = {
            **data,
            'symptomCount': len(data['symptoms']),
            'treatmentCount': len(data['treatments']),
            'medicationCount': len(data['medications']),
        }
    
    return jsonify({
        'codexMaladiae': full_codex,
        'oracleVersion': app.config['ORACLE_VERSION'],
        'ancientWisdomDate': app.config['ANCIENT_WISDOM_DATE'],
        'totalDiseases': len(full_codex)
    })


@app.route('/api/health')
def health():
    """💚 Check the Oracle's vital signs"""
    return jsonify({
        'status': 'The oracle pulses with life',
        'oracleType': 'symptom-based-healing-oracle',
        'diseasesCovered': len(CODEX_MALADIAE),
        'version': app.config['ORACLE_VERSION'],
        'wisdomAge': app.config['ANCIENT_WISDOM_DATE'],
        'mysticalEnergy': 'FULL',
        'oracleName': app.config['ORACLE_NAME'],
        'activeSince': app.config['ANCIENT_WISDOM_DATE'],
        'consultationsToday': 'Countless',
        'emoji': EMOJIS['crystal']
    })


# 🔮 Mystical Helper Functions
def generate_mystical_message(disease: str, confidence: float) -> str:
    """Generate a mystical message based on the diagnosis"""
    
    messages = {
        'Depression': [
            f"{EMOJIS['moon']} The shadows whisper of inner turmoil. "
            f"The lotus blooms even in muddy waters.",
            
            f"{EMOJIS['phoenix']} Your spirit carries a heavy burden, "
            f"but even the darkest night gives way to dawn."
        ],
        'High Blood Pressure': [
            f"{EMOJIS['heart']} The rivers of life flow with great force. "
            f"Find the calm within the storm.",
            
            f"{EMOJIS['balance']} Your vital essence burns bright. "
            f"Balance the inner fire with cooling wisdom."
        ],
        'Type 2 Diabetes': [
            f"{EMOJIS['herb']} The sweetness of life seeks equilibrium. "
            f"Nature provides the keys to harmony.",
            
            f"{EMOJIS['balance']} Your body's alchemy calls for balance. "
            f"Transform sweetness into strength."
        ]
    }
    
    disease_messages = messages.get(disease, [
        f"{EMOJIS['crystal']} The oracle sees your path to healing."
    ])
    
    # Add confidence to the message
    if confidence > 80:
        confidence_addition = "The signs are clear and strong."
    elif confidence > 50:
        confidence_addition = "The patterns are emerging."
    else:
        confidence_addition = "Seek further wisdom to clarify these signs."
    
    message = disease_messages[0] + " " + confidence_addition
    
    return message


# 🔥 The Sacred Flame - Oracle Activation
if __name__ == '__main__':
    # Print a mystical activation message
    print("""
╔═══════════════════════════════════════════════════════════════════╗
║                                                                   ║
║              🔮 MEDICI-AI HEALING ORACLE ACTIVATED 🔮            ║
║                                                                   ║
║         The ancient wisdom awakens to serve the seekers           ║
║                                                                   ║
╚═══════════════════════════════════════════════════════════════════╝
    """)
    
    print(f"{EMOJIS['crystal']} Oracle Version: {app.config['ORACLE_VERSION']}")
    print(f"{EMOJIS['star']} Diseases in Codex: {len(CODEX_MALADIAE)}")
    print(f"{EMOJIS['heart']} Portal Location: http://localhost:5000")
    print(f"{EMOJIS['eye']} The oracle gazes into the ether, awaiting supplicants...")
    print(f"\n{EMOJIS['warning']} Remember: This oracle guides, but mortal healers decide.")
    
    # Activate the mystical server
    app.run(debug=False, host='0.0.0.0', port=5000)