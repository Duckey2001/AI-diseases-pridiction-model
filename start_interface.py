#!/usr/bin/env python3
"""
╔═══════════════════════════════════════════════════════════════════╗
║           🧪 PHARMA-SAGE: The Alchemical Drug Oracle            ║
║        Where Ancient Apothecary Wisdom Meets Modern AI          ║
╚═══════════════════════════════════════════════════════════════════╝

A mystical launcher that awakens the Pharmaceutical Oracle,
transforming drug reviews into healing wisdom through
the ancient art of algorithmic alchemy.

═══════════════════════════════════════════════════════════════════
  🔮 SACRED ENDPOINTS:
  ├── 🌐 /              → The Oracle's Sacred Interface
  ├── 🧪 /api/predict   → Transmute Reviews into Wisdom
  └── 💚 /api/health    → Check the Oracle's Vital Signs
═══════════════════════════════════════════════════════════════════
"""

import os
import sys
import webbrowser
import time
import threading
import hashlib
from datetime import datetime
from flask import Flask, render_template_string, request, jsonify
from flask_cors import CORS
from typing import Dict, List, Optional
from dataclasses import dataclass, field

# Initialize the Alchemical Vessel
app = Flask(__name__)
CORS(app)

# 🔮 Oracle Configuration
app.config['ORACLE_NAME'] = 'PHARMA-SAGE'
app.config['ORACLE_VERSION'] = '2.0.0'
app.config['AWAKENING_TIME'] = datetime.now().strftime('%Y-%m-%d %H:%M:%S')

# 🎨 Mystical Constants
EMOJIS = {
    'crystal': '💎', 'star': '⭐', 'heart': '💚', 'brain': '🧠',
    'shield': '🛡️', 'scroll': '📜', 'potion': '🧪', 'caduceus': '⚕️',
    'eye': '🔮', 'warning': '⚠️', 'crown': '👑', 'phoenix': '🦅',
    'lotus': '🪷', 'moon': '🌙', 'sun': '☀️', 'balance': '⚖️',
    'herb': '🌿', 'mortar': '🧫', 'elixir': '🧪', 'book': '📚',
    'alembic': '⚗️', 'scales': '⚖️', 'flame': '🔥', 'water': '💧',
}

# 🧪 The Ancient Pharmacopoeia
PHARMACOPOEIA = {
    'Depression': {
        'ancient_name': 'Melancholia Obscura',
        'realm': 'Mind & Spirit',
        'element': 'Water ⊗ Earth',
        'healing_crystal': 'Amethyst',
        'healing_herb': 'St. John\'s Wort',
        'mantra': 'Through darkness, I find my light',
        'alchemical_color': 'purple-500',
    },
    'High Blood Pressure': {
        'ancient_name': 'Hypertonia Sanguinis',
        'realm': 'Heart & Vessels',
        'element': 'Fire ⊗ Air',
        'healing_crystal': 'Bloodstone',
        'healing_herb': 'Hawthorn Berry',
        'mantra': 'My heart beats with calm strength',
        'alchemical_color': 'red-500',
    },
    'Type 2 Diabetes': {
        'ancient_name': 'Diabetes Mellitus',
        'realm': 'Metabolism & Essence',
        'element': 'Earth ⊗ Fire',
        'healing_crystal': 'Citrine',
        'healing_herb': 'Cinnamon Bark',
        'mantra': 'Sweet balance flows through me',
        'alchemical_color': 'amber-500',
    }
}

# 📜 Ancient Treatment Scrolls
TREATMENT_SCROLLS = {
    'Depression': [
        '🌙 Administer SSRIs or SNRIs as primary elixirs',
        '🔮 Monitor the tides of mood and side effects',
        '📜 Schedule sacred council every 4-6 weeks',
        '🌿 Recommend the talking cure (CBT)',
        '☀️ Prescribe daily movement and light exposure'
    ],
    'High Blood Pressure': [
        '💚 Brew ACE inhibitors or calcium channel blockers',
        '⚖️ Measure the river of life twice daily',
        '🧂 Restrict the white crystal (sodium)',
        '🏃‍♂️ Move the vessel for 30 minutes daily',
        '🛡️ Consult the heart guardian regularly'
    ],
    'Type 2 Diabetes': [
        '🌿 Metformin is the primary healing herb',
        '💧 Monitor life essence (glucose) regularly',
        '🍃 Follow the sacred diabetic diet scroll',
        '⚡ Engage in 150 minutes of weekly movement',
        '👁️ Inspect the extremities for signs of decay'
    ]
}

# 🧪 Sacred Medication Recipes
MEDICATION_GRIMOIRE = {
    'Depression': [
        {'name': 'Sertraline (Zoloft)', 'dosage': '50-200mg daily', 'type': 'SSRI', 'essence': '🌸 Serenity Bloom'},
        {'name': 'Fluoxetine (Prozac)', 'dosage': '20-60mg daily', 'type': 'SSRI', 'essence': '🌙 Lunar Calm'},
        {'name': 'Venlafaxine (Effexor XR)', 'dosage': '75-225mg daily', 'type': 'SNRI', 'essence': '☀️ Solar Radiance'},
        {'name': 'Bupropion (Wellbutrin)', 'dosage': '150-300mg daily', 'type': 'NDRI', 'essence': '🦅 Phoenix Rising'}
    ],
    'High Blood Pressure': [
        {'name': 'Lisinopril (Zestril)', 'dosage': '10-40mg daily', 'type': 'ACE Inhibitor', 'essence': '💚 Heart\'s Ease'},
        {'name': 'Amlodipine (Norvasc)', 'dosage': '5-10mg daily', 'type': 'CCB', 'essence': '🌊 Flow Harmonizer'},
        {'name': 'Losartan (Cozaar)', 'dosage': '25-100mg daily', 'type': 'ARB', 'essence': '🛡️ Guardian\'s Guard'},
        {'name': 'Metoprolol (Lopressor)', 'dosage': '25-200mg daily', 'type': 'Beta Blocker', 'essence': '🌿 Rhythm Keeper'}
    ],
    'Type 2 Diabetes': [
        {'name': 'Metformin (Glucophage)', 'dosage': '500-2000mg daily', 'type': 'Biguanide', 'essence': '🌿 Sugar Bane'},
        {'name': 'Liraglutide (Victoza)', 'dosage': '0.6-1.8mg daily', 'type': 'GLP-1 Agonist', 'essence': '⚖️ Essence Balancer'},
        {'name': 'Empagliflozin (Jardiance)', 'dosage': '10-25mg daily', 'type': 'SGLT2 Inhibitor', 'essence': '🪷 Sweet Purge'},
        {'name': 'Semaglutide (Ozempic)', 'dosage': '0.25-1mg weekly', 'type': 'GLP-1 Agonist', 'essence': '👑 Metabolism Monarch'}
    ]
}


@dataclass
class AlchemicalVision:
    """A sacred vision from the pharmaceutical oracle"""
    condition: str
    confidence: float
    probabilities: List[Dict]
    recommendations: List[str]
    medications: List[Dict]
    sentiment: float
    ancient_wisdom: Dict
    vision_id: str
    timestamp: str = field(default_factory=lambda: datetime.now().isoformat())
    
    def to_oracle_response(self) -> Dict:
        """Transform vision into sacred API response"""
        return {
            'predictedCondition': self.condition,
            'ancientName': self.ancient_wisdom.get('ancient_name', 'Unknown'),
            'realm': self.ancient_wisdom.get('realm', 'Mystery'),
            'element': self.ancient_wisdom.get('element', 'Unknown'),
            'probabilities': self.probabilities,
            'confidence': self.confidence,
            'recommendations': self.recommendations,
            'medications': self.medications,
            'sentiment': self.sentiment,
            'healingCrystal': self.ancient_wisdom.get('healing_crystal', 'Clear Quartz'),
            'healingHerb': self.ancient_wisdom.get('healing_herb', 'Unknown'),
            'mantra': self.ancient_wisdom.get('mantra', 'I am healing'),
            'oracleMetadata': {
                'visionId': self.vision_id,
                'oracleName': app.config['ORACLE_NAME'],
                'version': app.config['ORACLE_VERSION'],
                'timestamp': self.timestamp
            }
        }


class PharmaceuticalOracle:
    """The grand alchemist that transmutes reviews into wisdom"""
    
    def __init__(self):
        self.pharmacopoeia = PHARMACOPOEIA
        self.treatment_scrolls = TREATMENT_SCROLLS
        self.medication_grimoire = MEDICATION_GRIMOIRE
        self.vision_counter = 0
    
    def analyze_review_sentiment(self, review_text: str) -> float:
        """Analyze the emotional essence of a review"""
        positive_words = ['effective', 'great', 'excellent', 'good', 'amazing', 
                         'wonderful', 'helped', 'better', 'improved', 'relief']
        negative_words = ['bad', 'terrible', 'awful', 'worst', 'side effects',
                         'didn\'t work', 'useless', 'waste', 'horrible', 'pain']
        
        text_lower = review_text.lower()
        
        positive_score = sum(1 for word in positive_words if word in text_lower)
        negative_score = sum(1 for word in negative_words if word in text_lower)
        
        if positive_score + negative_score == 0:
            return 50.0  # Neutral
        
        sentiment = (positive_score / (positive_score + negative_score)) * 100
        return sentiment
    
    def transmute_review(self, drug_name: str, rating: int, review_text: str) -> AlchemicalVision:
        """Transmute a drug review into alchemical wisdom"""
        
        # Analyze the emotional essence
        sentiment = self.analyze_review_sentiment(review_text)
        
        # Determine conditions and probabilities
        conditions = list(self.pharmacopoeia.keys())
        
        # Calculate base probabilities using mystical algorithms
        base_probs = []
        drug_lower = drug_name.lower()
        
        # Depression indicators
        if any(word in drug_lower for word in ['zoloft', 'prozac', 'antidepressant', 'celexa']):
            base_probs.append(0.65)
        elif any(word in review_text.lower() for word in ['sad', 'depressed', 'anxiety', 'mood']):
            base_probs.append(0.55)
        else:
            base_probs.append(0.15)
        
        # Blood Pressure indicators
        if any(word in drug_lower for word in ['lisinopril', 'pressure', 'heart', 'norvasc']):
            base_probs.append(0.60)
        elif any(word in review_text.lower() for word in ['pressure', 'headache', 'dizzy', 'chest']):
            base_probs.append(0.50)
        else:
            base_probs.append(0.20)
        
        # Diabetes indicators
        if any(word in drug_lower for word in ['metformin', 'insulin', 'diabetes', 'sugar']):
            base_probs.append(0.70)
        elif any(word in review_text.lower() for word in ['sugar', 'glucose', 'thirst', 'urination']):
            base_probs.append(0.45)
        else:
            base_probs.append(0.18)
        
        # Apply rating modifier
        rating_modifier = (rating - 3) * 0.05
        base_probs = [p + rating_modifier for p in base_probs]
        
        # Normalize probabilities
        total = sum(base_probs)
        probabilities = [(p / total) * 100 for p in base_probs]
        
        # Find the most likely condition
        max_idx = probabilities.index(max(probabilities))
        predicted_condition = conditions[max_idx]
        
        # Get ancient wisdom
        ancient_wisdom = self.pharmacopoeia.get(predicted_condition, {})
        
        # Generate unique vision ID
        self.vision_counter += 1
        vision_id = hashlib.md5(
            f"{predicted_condition}{datetime.now().isoformat()}{self.vision_counter}".encode()
        ).hexdigest()[:8]
        
        return AlchemicalVision(
            condition=predicted_condition,
            confidence=max(probabilities),
            probabilities=[
                {'condition': cond, 'probability': prob, 
                 'ancientName': self.pharmacopoeia[cond]['ancient_name'],
                 'realm': self.pharmacopoeia[cond]['realm'],
                 'element': self.pharmacopoeia[cond]['element']}
                for cond, prob in zip(conditions, probabilities)
            ],
            recommendations=self.treatment_scrolls.get(predicted_condition, []),
            medications=self.medication_grimoire.get(predicted_condition, []),
            sentiment=sentiment,
            ancient_wisdom=ancient_wisdom,
            vision_id=vision_id
        )
    
    def generate_oracle_message(self, condition: str, confidence: float) -> str:
        """Generate a mystical message from the oracle"""
        messages = {
            'Depression': f"{EMOJIS['moon']} The shadows reveal their secrets. {self.pharmacopoeia['Depression']['mantra']}",
            'High Blood Pressure': f"{EMOJIS['heart']} The rivers of life speak loudly. {self.pharmacopoeia['High Blood Pressure']['mantra']}",
            'Type 2 Diabetes': f"{EMOJIS['herb']} The sweetness seeks balance. {self.pharmacopoeia['Type 2 Diabetes']['mantra']}"
        }
        
        msg = messages.get(condition, f"{EMOJIS['crystal']} The oracle sees your path.")
        
        if confidence > 80:
            msg += " The signs are unmistakable."
        elif confidence > 50:
            msg += " The patterns are emerging clearly."
        else:
            msg += " Seek further wisdom to clarify these signs."
        
        return msg


# Initialize the Oracle
pharma_oracle = PharmaceuticalOracle()

# Load the HTML interface
try:
    with open('smart_drug_interface_enhanced.html', 'r', encoding='utf-8') as f:
        interface_html = f.read()
except FileNotFoundError:
    # Fallback mystical interface
    interface_html = """
    <!DOCTYPE html>
    <html>
    <head>
        <title>PHARMA-SAGE - The Alchemical Drug Oracle</title>
        <style>
            body {
                background: linear-gradient(135deg, #1a1a2e 0%, #16213e 100%);
                color: #e0e0e0;
                font-family: 'Segoe UI', sans-serif;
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
                background: linear-gradient(to right, #a78bfa, #c4b5fd);
                -webkit-background-clip: text;
                -webkit-text-fill-color: transparent;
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
            <h1>🧪 PHARMA-SAGE</h1>
            <p>The Alchemical Drug Oracle</p>
            <p>Transmuting reviews into healing wisdom...</p>
            <div class="warning">
                ⚠️ This oracle provides guidance only. Always consult flesh-and-blood healers.
            </div>
        </div>
    </body>
    </html>
    """


# 🌐 Sacred Routes
@app.route('/')
def home():
    """The Oracle's Sacred Interface"""
    return interface_html


@app.route('/api/predict', methods=['POST'])
def predict():
    """🧪 Transmute drug review into alchemical wisdom"""
    try:
        data = request.json
        drug_name = data.get('drugName', '')
        rating = data.get('rating', 5)
        review_text = data.get('reviewText', '')
        
        if not drug_name or not review_text:
            return jsonify({
                'error': 'The oracle requires both a potion name and your experience',
                'mysticalGuidance': 'Please provide the drug name and describe your experience'
            }), 400
        
        # Channel the oracle's vision
        vision = pharma_oracle.transmute_review(drug_name, rating, review_text)
        
        # Transform into sacred response
        response = vision.to_oracle_response()
        
        # Add oracle's mystical message
        response['oracleMessage'] = pharma_oracle.generate_oracle_message(
            vision.condition, 
            vision.confidence
        )
        
        # Add alchemical insights
        response['alchemicalInsights'] = {
            'sentiment': f"{vision.sentiment:.1f}% positive essence",
            'ratingHarmony': f"{rating}/5 star alignment",
            'elements': vision.ancient_wisdom.get('element', 'Unknown'),
            'realm': vision.ancient_wisdom.get('realm', 'Mystery')
        }
        
        return jsonify(response)
        
    except Exception as e:
        return jsonify({
            'error': f'The alchemical transmutation failed: {str(e)}',
            'mysticalGuidance': 'Please try your consultation again'
        }), 500


@app.route('/api/health')
def health():
    """💚 Check the Oracle's vital signs"""
    return jsonify({
        'status': 'The oracle pulses with ancient wisdom',
        'oracleName': app.config['ORACLE_NAME'],
        'version': app.config['ORACLE_VERSION'],
        'awakeningTime': app.config['AWAKENING_TIME'],
        'visionsChanneled': pharma_oracle.vision_counter,
        'conditionsKnown': len(PHARMACOPOEIA),
        'medicationsInGrimoire': sum(len(meds) for meds in MEDICATION_GRIMOIRE.values()),
        'mysticalEnergy': 'FULL',
        'elements': ['Water', 'Fire', 'Earth', 'Air'],
        'emoji': EMOJIS['crystal']
    })


@app.route('/api/pharmacopoeia', methods=['GET'])
def get_pharmacopoeia():
    """📜 Reveal the ancient pharmacopoeia"""
    return jsonify({
        'pharmacopoeia': PHARMACOPOEIA,
        'treatmentScrolls': TREATMENT_SCROLLS,
        'medicationGrimoire': MEDICATION_GRIMOIRE,
        'totalConditions': len(PHARMACOPOEIA),
        'oracleName': app.config['ORACLE_NAME']
    })


def open_browser():
    """Open the sacred portal after a brief meditation"""
    time.sleep(2)
    webbrowser.open('http://localhost:5000')
    print(f"\n{EMOJIS['eye']} The sacred portal has been opened in your viewing crystal")


def print_activation_ritual():
    """Print the mystical activation sequence"""
    print("""
╔═══════════════════════════════════════════════════════════════════╗
║                                                                   ║
║         🧪 PHARMA-SAGE ALCHEMICAL ORACLE ACTIVATED 🧪           ║
║                                                                   ║
║     The ancient wisdom of pharmaceutical alchemy awakens...      ║
║                                                                   ║
╚═══════════════════════════════════════════════════════════════════╝
    """)
    
    print(f"{EMOJIS['crystal']} Oracle: {app.config['ORACLE_NAME']} v{app.config['ORACLE_VERSION']}")
    print(f"{EMOJIS['star']} Conditions in Pharmacopoeia: {len(PHARMACOPOEIA)}")
    print(f"{EMOJIS['potion']} Medications in Grimoire: {sum(len(meds) for meds in MEDICATION_GRIMOIRE.values())}")
    print(f"{EMOJIS['heart']} Sacred Portal: http://localhost:5000")
    print(f"{EMOJIS['eye']} The oracle gazes into the alchemical flames, awaiting seekers...")
    print(f"\n{EMOJIS['warning']} Remember: This oracle guides, but mortal healers must decide.")
    print(f"{EMOJIS['scales']} Balance wisdom with professional counsel.\n")


if __name__ == '__main__':
    # Perform the activation ritual
    print_activation_ritual()
    
    # Open browser in separate thread
    browser_thread = threading.Thread(target=open_browser)
    browser_thread.daemon = True
    browser_thread.start()
    
    # Activate the alchemical server
    app.run(debug=False, host='0.0.0.0', port=5000)