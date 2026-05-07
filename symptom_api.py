#!/usr/bin/env python3
"""
╔═══════════════════════════════════════════════════════════════════╗
║           🔮 MEDICI-AI: The Digital Healing Oracle              ║
║        Ancient Wisdom meets Modern Medical Intelligence         ║
╚═══════════════════════════════════════════════════════════════════╝

A mystical API that deciphers the body's whispers through symptoms,
channeling ancient healing knowledge through modern algorithms.

═══════════════════════════════════════════════════════════════════
  🌟 SACRED ENDPOINTS:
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
import hashlib
from datetime import datetime
from typing import Dict, List, Optional
from dataclasses import dataclass, field

# Initialize the mystical vessel
app = Flask(__name__)
CORS(app)

app.config['ORACLE_NAME'] = 'MEDICI-AI'
app.config['ORACLE_VERSION'] = '2.0.0'

# 🎨 Mystical Constants
EMOJIS = {
    'herb': '🌿', 'crystal': '💎', 'star': '⭐', 'heart': '💚',
    'brain': '🧠', 'shield': '🛡️', 'scroll': '📜', 'potion': '🧪',
    'caduceus': '⚕️', 'eye': '🔮', 'warning': '⚠️', 'crown': '👑',
    'phoenix': '🦅', 'lotus': '🪷', 'moon': '🌙', 'sun': '☀️', 'balance': '⚖️',
}

# 🏥 The Ancient Codex of Maladies
# Each entry is a carefully preserved scroll of healing wisdom
CODEX_MALADIAE = {
    'Depression': {
        'realm': 'Mind & Spirit',
        'ancient_name': 'Melancholia Obscura',
        'humors_affected': ['Black Bile', 'Phlegm'],
        'elemental_imbalance': 'Earth ⊗ Water',
        'healing_crystal': 'Amethyst',
        'healing_herb': 'St. John\'s Wort',
        'mantra': 'Through darkness, I find my light',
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
            {'name': 'Sertraline (Zoloft)', 'dosage': '50-200mg daily', 'type': 'SSRI',
             'common_side_effects': 'Nausea, insomnia, sexual dysfunction', 'mystical_essence': f'{EMOJIS["lotus"]} Serenity Bloom'},
            {'name': 'Fluoxetine (Prozac)', 'dosage': '20-60mg daily', 'type': 'SSRI',
             'common_side_effects': 'Headache, nausea, anxiety', 'mystical_essence': f'{EMOJIS["moon"]} Lunar Calm'},
            {'name': 'Venlafaxine (Effexor XR)', 'dosage': '75-225mg daily', 'type': 'SNRI',
             'common_side_effects': 'Dizziness, dry mouth, sweating', 'mystical_essence': f'{EMOJIS["sun"]} Solar Radiance'},
            {'name': 'Bupropion (Wellbutrin)', 'dosage': '150-300mg daily', 'type': 'NDRI',
             'common_side_effects': 'Insomnia, dry mouth, headache', 'mystical_essence': f'{EMOJIS["phoenix"]} Phoenix Rising'}
        ],
        'next_steps': [
            'Schedule appointment with psychiatrist',
            'Start therapy sessions (CBT recommended)',
            'Monitor mood changes daily',
            'Follow up in 4-6 weeks',
            'Consider lifestyle modifications'
        ],
        'emergency_signs': [
            'Suicidal thoughts', 'Self-harm urges', 'Severe mood swings', 'Inability to care for self'
        ]
    },
    'High Blood Pressure': {
        'realm': 'Heart & Vessels',
        'ancient_name': 'Hypertonia Sanguinis',
        'humors_affected': ['Blood', 'Yellow Bile'],
        'elemental_imbalance': 'Fire ⊗ Air',
        'healing_crystal': 'Bloodstone',
        'healing_herb': 'Hawthorn Berry',
        'mantra': 'My heart beats with calm strength',
        'symptoms': [
            'headache', 'dizziness', 'chest pain', 'shortness of breath', 
            'high blood pressure', 'vision problems', 'nosebleeds', 'fatigue',
            'swelling', 'heart palpitations', 'difficulty breathing'
        ],
        'treatments': [
            'ACE Inhibitors', 'Beta Blockers', 'Calcium Channel Blockers',
            'Lifestyle modifications (diet, exercise)', 'Sodium restriction', 'Regular monitoring'
        ],
        'medications': [
            {'name': 'Lisinopril (Zestril)', 'dosage': '10-40mg daily', 'type': 'ACE Inhibitor',
             'common_side_effects': 'Dry cough, dizziness, headache', 'mystical_essence': f'{EMOJIS["heart"]} Heart\'s Ease'},
            {'name': 'Amlodipine (Norvasc)', 'dosage': '5-10mg daily', 'type': 'Calcium Channel Blocker',
             'common_side_effects': 'Swelling, dizziness, flushing', 'mystical_essence': f'{EMOJIS["balance"]} Flow Harmonizer'},
            {'name': 'Losartan (Cozaar)', 'dosage': '25-100mg daily', 'type': 'ARB',
             'common_side_effects': 'Dizziness, hyperkalemia', 'mystical_essence': f'{EMOJIS["shield"]} Guardian\'s Guard'},
            {'name': 'Metoprolol (Lopressor)', 'dosage': '25-200mg daily', 'type': 'Beta Blocker',
             'common_side_effects': 'Fatigue, cold hands, slow heartbeat', 'mystical_essence': f'{EMOJIS["herb"]} Rhythm Keeper'}
        ],
        'next_steps': [
            'Monitor blood pressure daily', 'Reduce sodium intake to <2,300mg/day',
            'Regular cardiovascular exercise (30 min/day)', 'Follow up with cardiologist',
            'Weight management'
        ],
        'emergency_signs': [
            'Severe chest pain', 'Severe headache', 'Difficulty speaking',
            'Numbness/weakness on one side', 'Vision changes'
        ]
    },
    'Type 2 Diabetes': {
        'realm': 'Metabolism & Essence',
        'ancient_name': 'Diabetes Mellitus',
        'humors_affected': ['Phlegm', 'Blood'],
        'elemental_imbalance': 'Water ⊗ Earth',
        'healing_crystal': 'Citrine',
        'healing_herb': 'Cinnamon Bark',
        'mantra': 'Sweet balance flows through me',
        'symptoms': [
            'frequent urination', 'blurred vision', 'fatigue', 'weight changes', 
            'numbness', 'increased thirst', 'slow healing', 'frequent infections',
            'dark skin patches', 'tingling in hands/feet'
        ],
        'treatments': [
            'Metformin therapy', 'GLP-1 agonists', 'SGLT2 inhibitors',
            'Dietary modifications and exercise', 'Blood glucose monitoring', 'Weight management'
        ],
        'medications': [
            {'name': 'Metformin (Glucophage)', 'dosage': '500-2000mg daily', 'type': 'Biguanide',
             'common_side_effects': 'GI upset, diarrhea, nausea', 'mystical_essence': f'{EMOJIS["herb"]} Sugar Bane'},
            {'name': 'Liraglutide (Victoza)', 'dosage': '0.6-1.8mg daily', 'type': 'GLP-1 Agonist',
             'common_side_effects': 'Nausea, vomiting, pancreatitis risk', 'mystical_essence': f'{EMOJIS["balance"]} Essence Balancer'},
            {'name': 'Empagliflozin (Jardiance)', 'dosage': '10-25mg daily', 'type': 'SGLT2 Inhibitor',
             'common_side_effects': 'UTI, genital infections, dehydration', 'mystical_essence': f'{EMOJIS["lotus"]} Sweet Purge'},
            {'name': 'Semaglutide (Ozempic)', 'dosage': '0.25-1mg weekly', 'type': 'GLP-1 Agonist',
             'common_side_effects': 'Nausea, diarrhea, abdominal pain', 'mystical_essence': f'{EMOJIS["crown"]} Metabolism Monarch'}
        ],
        'next_steps': [
            'Monitor blood glucose levels regularly', 'Follow diabetic diet plan',
            'Regular physical activity (150 min/week)', 'Regular follow-up with endocrinologist',
            'Foot care and regular check-ups'
        ],
        'emergency_signs': [
            'Very high blood sugar (>400)', 'Confusion or difficulty speaking',
            'Loss of consciousness', 'Severe dehydration', 'Fruity-smelling breath'
        ]
    }
}

@dataclass
class OracleVision:
    """A sacred insight from the healing oracle"""
    disease: str
    confidence: float
    matching_symptoms: List[str]
    ancient_wisdom: Dict
    vision_id: str
    timestamp: str = field(default_factory=lambda: datetime.now().isoformat())
    
    def to_mystical_response(self) -> Dict:
        """Transform this vision into a sacred API response"""
        return {
            'predictedDisease': self.disease,
            'confidence': self.confidence,
            'matchingSymptoms': self.matching_symptoms,
            'ancientWisdom': {
                'realm': self.ancient_wisdom.get('realm', 'Unknown Realm'),
                'ancientName': self.ancient_wisdom.get('ancient_name'),
                'elementalImbalance': self.ancient_wisdom.get('elemental_imbalance'),
                'healingCrystal': self.ancient_wisdom.get('healing_crystal'),
                'healingHerb': self.ancient_wisdom.get('healing_herb'),
                'mantra': self.ancient_wisdom.get('mantra'),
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
    """Deciphers the language of bodily symptoms"""
    
    def __init__(self):
        self.codex = CODEX_MALADIAE
        self._cache = {}
        
    def extract_symptoms_from_text(self, text: str) -> List[str]:
        """Extract symptoms like gathering herbs in a mystical garden"""
        if not text:
            return []
        
        text_hash = hashlib.md5(text.lower().encode()).hexdigest()
        if text_hash in self._cache:
            return self._cache[text_hash]
        
        words = re.sub(r'[^\w\s]', ' ', text.lower()).split()
        found_symptoms = []
        
        for disease, data in self.codex.items():
            for symptom in data['symptoms']:
                if self._symptom_matches(symptom, words):
                    found_symptoms.append(symptom)
        
        unique_symptoms = list(dict.fromkeys(found_symptoms))
        self._cache[text_hash] = unique_symptoms
        return unique_symptoms
    
    def _symptom_matches(self, symptom: str, words: List[str]) -> bool:
        """Check if a symptom appears in the purified words"""
        symptom_parts = symptom.split()
        # Direct sequence match for multi-word symptoms
        if len(symptom_parts) > 1:
            for i in range(len(words) - len(symptom_parts) + 1):
                if words[i:i+len(symptom_parts)] == symptom_parts:
                    return True
        # Partial or single-word match
        return any(word in symptom or symptom in word for word in words)
    
    def channel_diagnosis(self, symptoms: List[str], age_group: str = "", duration: str = "") -> OracleVision:
        """Channel a diagnosis through the mystical oracle"""
        if not symptoms:
            return None
        
        disease_alignments = self._calculate_alignments(symptoms, age_group, duration)
        if not disease_alignments:
            return None
        
        best_disease, best_score = max(disease_alignments.items(), key=lambda x: x[1]['alignment'])
        confidence = min(95, best_score['alignment'] * 100)
        vision_id = hashlib.md5(f"{best_disease}{datetime.now().isoformat()}".encode()).hexdigest()[:8]
        
        return OracleVision(
            disease=best_disease,
            confidence=confidence,
            matching_symptoms=best_score['matching_symptoms'],
            ancient_wisdom=best_score['data'],
            vision_id=vision_id
        )
    
    def _calculate_alignments(self, symptoms, age_group, duration):
        """Calculate how symptoms align with each disease's humoral makeup"""
        alignments = {}
        for disease, data in self.codex.items():
            matching = [s for s in symptoms if s in data['symptoms']]
            if not matching:
                continue
            
            score = len(matching) / len(data['symptoms'])
            # Apply age and duration modifiers
            if disease == 'Type 2 Diabetes' and age_group in ['46-60', '60+']:
                score *= 1.2
            elif disease == 'High Blood Pressure' and age_group in ['46-60', '60+']:
                score *= 1.15
            elif disease == 'Depression' and age_group in ['18-30', '31-45']:
                score *= 1.1
            if duration in ['3+ months', '1-3-months']:
                score *= 1.1
                
            alignments[disease] = {'alignment': min(score, 0.95), 'matching_symptoms': matching, 'data': data}
        return alignments

def generate_mystical_message(disease: str, confidence: float) -> str:
    """Generate oracle guidance based on diagnosis"""
    messages = {
        'Depression': f"{EMOJIS['moon']} The shadows reveal inner turmoil. The lotus blooms even in muddy waters.",
        'High Blood Pressure': f"{EMOJIS['heart']} The rivers of life flow with great force. Find calm within the storm.",
        'Type 2 Diabetes': f"{EMOJIS['herb']} The sweetness of life seeks equilibrium. Nature provides the keys to harmony."
    }
    msg = messages.get(disease, f"{EMOJIS['crystal']} The oracle sees your path to healing.")
    if confidence > 80: msg += " The signs are clear and strong."
    elif confidence > 50: msg += " The patterns are emerging."
    else: msg += " Seek further wisdom to clarify these signs."
    return msg

# Initialize the decoder
oracle = MysticalSymptomDecoder()

# 🌐 Sacred Routes
@app.route('/')
def home():
    """The Oracle's Sacred Interface"""
    try:
        with open('symptom_based_interface.html', 'r', encoding='utf-8') as f:
            return f.read()
    except FileNotFoundError:
        return render_template_string('''
        <!DOCTYPE html><html><head><title>{{ config.ORACLE_NAME }} - The Healing Oracle</title>
        <style>body{background:linear-gradient(135deg,#1a1a2e 0%,#16213e 100%);color:#e0e0e0;font-family:'Segoe UI',sans-serif;min-height:100vh;display:flex;justify-content:center;align-items:center;margin:0;padding:20px}
        .oracle-container{background:rgba(255,255,255,0.1);backdrop-filter:blur(10px);border-radius:20px;padding:40px;max-width:600px;text-align:center;box-shadow:0 8px 32px rgba(0,0,0,0.3)}
        h1{font-size:2.5em;margin-bottom:10px}.subtitle{color:#a0a0a0;margin-bottom:30px}
        .api-links{display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:15px;margin-top:30px}
        .api-link{background:rgba(255,255,255,0.1);border:1px solid rgba(255,255,255,0.2);border-radius:10px;padding:15px;color:#e0e0e0;text-decoration:none;transition:all 0.3s}
        .api-link:hover{background:rgba(255,255,255,0.2);transform:translateY(-2px)}
        .warning{margin-top:30px;padding:15px;background:rgba(255,193,7,0.1);border-left:4px solid #ffc107;border-radius:5px;text-align:left}</style></head>
        <body><div class="oracle-container"><h1>🔮 {{ config.ORACLE_NAME }}</h1><p class="subtitle">The Digital Healing Oracle</p>
        <p>Channel your symptoms through our mystical API to receive ancient healing wisdom</p>
        <div class="api-links"><a href="/api/predict" class="api-link"><div>🔮 Channel Diagnosis</div><small>POST /api/predict</small></a>
        <a href="/api/symptoms" class="api-link"><div>📜 Symptom Lexicon</div><small>GET /api/symptoms</small></a>
        <a href="/api/diseases" class="api-link"><div>🏥 Malady Codex</div><small>GET /api/diseases</small></a>
        <a href="/api/health" class="api-link"><div>💚 Oracle Vital Signs</div><small>GET /api/health</small></a></div>
        <div class="warning">{{ EMOJIS['warning'] }} <strong>Sacred Disclaimer:</strong> This oracle provides mystical guidance only. Always consult flesh-and-blood healers for serious ailments.</div></div></body></html>''', EMOJIS=EMOJIS)

@app.route('/api/predict', methods=['POST'])
def predict():
    """🔮 Channel a diagnosis from the mystical ether"""
    try:
        data = request.json
        text = data.get('customSymptoms', '')
        if not text:
            return jsonify({'error': 'The oracle cannot divine without hearing your symptoms'}), 400
        
        symptoms = oracle.extract_symptoms_from_text(text)
        if not symptoms:
            return jsonify({'error': 'The oracle cannot recognize these symptoms. Please be more specific.'}), 400
        
        vision = oracle.channel_diagnosis(symptoms, data.get('ageGroup', ''), data.get('duration', ''))
        if not vision:
            return jsonify({'error': 'Unable to determine condition from the symptoms provided.'}), 400
        
        response = vision.to_mystical_response()
        response['oracleMessage'] = generate_mystical_message(vision.disease, vision.confidence)
        return jsonify(response)
    except Exception as e:
        return jsonify({'error': f'The oracle\'s vision was clouded: {str(e)}'}), 500

@app.route('/api/symptoms', methods=['GET'])
def get_symptoms():
    """📜 Reveal the sacred lexicon of all known symptoms"""
    all_symptoms = sorted(list(set(s for data in CODEX_MALADIAE.values() for s in data['symptoms'])))
    return jsonify({'symptoms': all_symptoms, 'diseases': list(CODEX_MALADIAE.keys()), 'oracleMessage': f'The oracle recognizes {len(all_symptoms)} mystical signs'})

@app.route('/api/diseases', methods=['GET'])
def get_diseases():
    """🏥 Unlock the complete Codex Maladiae"""
    return jsonify({'codexMaladiae': CODEX_MALADIAE, 'oracleVersion': app.config['ORACLE_VERSION'], 'totalDiseases': len(CODEX_MALADIAE)})

@app.route('/api/health')
def health():
    """💚 Check the Oracle's vital signs"""
    return jsonify({'status': 'The oracle pulses with life', 'oracleType': 'symptom-based-healing-oracle', 'diseasesCovered': len(CODEX_MALADIAE), 'version': app.config['ORACLE_VERSION'], 'oracleName': app.config['ORACLE_NAME']})

if __name__ == '__main__':
    print("""
╔═══════════════════════════════════════════════════════════════════╗
║              🔮 MEDICI-AI HEALING ORACLE ACTIVATED 🔮            ║
║         The ancient wisdom awakens to serve the seekers           ║
╚═══════════════════════════════════════════════════════════════════╝
    """)
    print(f"{EMOJIS['crystal']} Oracle Version: {app.config['ORACLE_VERSION']}")
    print(f"{EMOJIS['star']} Diseases in Codex: {len(CODEX_MALADIAE)}")
    print(f"{EMOJIS['heart']} Portal Location: http://localhost:5000")
    print(f"{EMOJIS['eye']} The oracle gazes into the ether, awaiting supplicants...")
    print(f"\n{EMOJIS['warning']} Remember: This oracle guides, but mortal healers decide.")
    app.run(debug=False, host='0.0.0.0', port=5000)