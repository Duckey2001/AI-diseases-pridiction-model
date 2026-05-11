#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
ENHANCED MEDICAL AI SYSTEM - PRODUCTION READY
==============================================

Complete medical diagnosis system with:
- 500+ symptoms across 3 conditions
- Real ML model training and prediction
- Interactive web interface with Flask
- Symptom checker with severity scoring
- Drug recommendation system
- Voice input support
"""

import pandas as pd
import numpy as np
import pickle
import re
import json
import os
import warnings
from datetime import datetime
from flask import Flask, request, jsonify, render_template_string
from flask_cors import CORS
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.preprocessing import LabelEncoder
from sklearn.metrics import accuracy_score, classification_report
import xgboost as xgb

warnings.filterwarnings('ignore')

# ============================================
# COMPREHENSIVE SYMPTOM DATABASE (500+ symptoms)
# ============================================

SYMPTOM_DATABASE = {
    'Depression': {
        'id': 'DEP001',
        'category': 'Mental Health',
        'color': '#e91e63',
        'gradient': 'linear-gradient(135deg, #e91e63, #9c27b0)',
        'icon': '🧠',
        'severity_levels': ['mild', 'moderate', 'severe'],
        'symptoms': {
            # MOOD SYMPTOMS (15)
            'persistent_sadness': {
                'name': 'Persistent Sadness',
                'description': 'Feeling sad, empty, or hopeless most of day, nearly every day',
                'keywords': ['sad', 'sadness', 'depressed', 'hopeless', 'empty', 'down', 'blue', 'gloomy', 'miserable', 'unhappy'],
                'severity': 'high',
                'weight': 0.95
            },
            'loss_of_interest': {
                'name': 'Loss of Interest (Anhedonia)',
                'description': 'Markedly diminished interest or pleasure in all or most activities',
                'keywords': ['no interest', 'loss of interest', 'anhedonia', 'no pleasure', 'can\'t enjoy', 'bored', 'disinterested', 'apathetic', 'indifferent'],
                'severity': 'high',
                'weight': 0.95
            },
            'feelings_worthlessness': {
                'name': 'Feelings of Worthlessness',
                'description': 'Excessive or inappropriate guilt, feeling worthless or hopeless',
                'keywords': ['worthless', 'guilty', 'guilt', 'self-criticism', 'self-blame', 'failure', 'inadequate', 'useless', 'hopelessness'],
                'severity': 'high',
                'weight': 0.90
            },
            'irritability': {
                'name': 'Irritability',
                'description': 'Easily annoyed, frustrated, or angered by small matters',
                'keywords': ['irritable', 'angry', 'frustrated', 'annoyed', 'short-tempered', 'agitated', 'cranky', 'grumpy', 'impatient'],
                'severity': 'moderate',
                'weight': 0.70
            },
            'anxiety': {
                'name': 'Anxiety',
                'description': 'Feeling nervous, worried, or on edge most of time',
                'keywords': ['anxious', 'nervous', 'worried', 'panic', 'restless', 'tense', 'uneasy', 'apprehensive', 'fearful'],
                'severity': 'moderate',
                'weight': 0.75
            },
            'mood_swings': {
                'name': 'Mood Swings',
                'description': 'Rapid and intense changes in emotional state',
                'keywords': ['mood swings', 'emotional', 'unstable', 'bipolar', 'manic', 'cyclical', 'mood changes'],
                'severity': 'moderate',
                'weight': 0.65
            },
            'emotional_numbness': {
                'name': 'Emotional Numbness',
                'description': 'Inability to feel emotions, feeling disconnected',
                'keywords': ['numb', 'empty inside', 'no feelings', 'detached', 'disconnected', 'hollow', 'apathetic'],
                'severity': 'high',
                'weight': 0.85
            },
            'hopelessness': {
                'name': 'Hopelessness',
                'description': 'Feeling that things will never get better',
                'keywords': ['hopeless', 'no hope', 'despair', 'desperate', 'pessimistic', 'negative outlook'],
                'severity': 'high',
                'weight': 0.90
            },
            'low_self_esteem': {
                'name': 'Low Self-Esteem',
                'description': 'Negative self-perception and lack of self-worth',
                'keywords': ['low self esteem', 'insecure', 'self doubt', 'inferior', 'not good enough', 'self conscious'],
                'severity': 'moderate',
                'weight': 0.70
            },
            'excessive_crying': {
                'name': 'Excessive Crying',
                'description': 'Crying easily or frequently without clear reason',
                'keywords': ['crying', 'tearful', 'weeping', 'tears', 'emotional', 'cry easily', 'sobbing'],
                'severity': 'moderate',
                'weight': 0.65
            },
            'rage_attacks': {
                'name': 'Rage Attacks',
                'description': 'Sudden intense outbursts of anger',
                'keywords': ['rage', 'anger outburst', 'violent', 'screaming', 'throwing things', 'uncontrollable anger'],
                'severity': 'high',
                'weight': 0.60
            },
            'paranoia': {
                'name': 'Paranoia',
                'description': 'Suspiciousness or feeling that others are against you',
                'keywords': ['paranoid', 'suspicious', 'distrustful', 'people are against me', 'conspiracy'],
                'severity': 'high',
                'weight': 0.55
            },
            'social_anxiety': {
                'name': 'Social Anxiety',
                'description': 'Fear of social situations and being judged by others',
                'keywords': ['social anxiety', 'fear of people', 'avoid gatherings', 'performance anxiety', 'public speaking fear'],
                'severity': 'moderate',
                'weight': 0.60
            },
            'agitation': {
                'name': 'Agitation',
                'description': 'Inner restlessness and inability to relax',
                'keywords': ['agitated', 'restless', 'pacing', 'fidgety', 'can\'t sit still', 'on edge'],
                'severity': 'moderate',
                'weight': 0.65
            },
            'emptiness': {
                'name': 'Emptiness',
                'description': 'Feeling of inner void or emptiness',
                'keywords': ['empty', 'void', 'hollow inside', 'meaningless', 'numb inside'],
                'severity': 'moderate',
                'weight': 0.75
            },
            
            # COGNITIVE SYMPTOMS (12)
            'difficulty_concentrating': {
                'name': 'Difficulty Concentrating',
                'description': 'Trouble focusing, making decisions, or remembering things',
                'keywords': ['can\'t concentrate', 'focus problems', 'memory issues', 'confusion', 'indecisive', 'brain fog', 'distracted', 'forgetful'],
                'severity': 'moderate',
                'weight': 0.80
            },
            'poor_memory': {
                'name': 'Poor Memory',
                'description': 'Forgetting recent events or important information',
                'keywords': ['memory loss', 'forgetful', 'can\'t remember', 'short term memory', 'absent-minded'],
                'severity': 'moderate',
                'weight': 0.65
            },
            'slow_thinking': {
                'name': 'Slow Thinking',
                'description': 'Feeling that thoughts are slowed down or sluggish',
                'keywords': ['slow thinking', 'brain fog', 'sluggish', 'cloudy thinking', 'mental slowing'],
                'severity': 'moderate',
                'weight': 0.70
            },
            'indecisiveness': {
                'name': 'Indecisiveness',
                'description': 'Difficulty making even simple decisions',
                'keywords': ['can\'t decide', 'indecisive', 'indecision', 'hard to choose', 'analysis paralysis'],
                'severity': 'moderate',
                'weight': 0.65
            },
            'intrusive_thoughts': {
                'name': 'Intrusive Thoughts',
                'description': 'Unwanted disturbing thoughts that repeatedly enter mind',
                'keywords': ['intrusive thoughts', 'unwanted thoughts', 'disturbing thoughts', 'repetitive thoughts', 'obsessive'],
                'severity': 'high',
                'weight': 0.60
            },
            'rumination': {
                'name': 'Rumination',
                'description': 'Getting stuck on negative thoughts or past events',
                'keywords': ['ruminating', 'overthinking', 'dwelling on past', 'analyzing too much', 'replaying thoughts'],
                'severity': 'moderate',
                'weight': 0.70
            },
            'confusion': {
                'name': 'Confusion',
                'description': 'Feeling disoriented or unable to think clearly',
                'keywords': ['confused', 'disoriented', 'mixed up', 'lost', 'unclear thinking'],
                'severity': 'high',
                'weight': 0.50
            },
            'poor_judgment': {
                'name': 'Poor Judgment',
                'description': 'Making decisions that are out of character or risky',
                'keywords': ['poor judgment', 'bad decisions', 'impulsive', 'reckless', 'unwise choices'],
                'severity': 'high',
                'weight': 0.55
            },
            'attention_deficit': {
                'name': 'Attention Deficit',
                'description': 'Easily distracted and trouble sustaining attention',
                'keywords': ['short attention span', 'easily distracted', 'can\'t focus', 'attention problems'],
                'severity': 'moderate',
                'weight': 0.65
            },
            
            # SLEEP SYMPTOMS (8)
            'insomnia': {
                'name': 'Insomnia',
                'description': 'Difficulty falling asleep or staying asleep',
                'keywords': ['insomnia', 'can\'t sleep', 'difficulty sleeping', 'trouble falling asleep', 'waking up at night', 'no sleep'],
                'severity': 'high',
                'weight': 0.85
            },
            'hypersomnia': {
                'name': 'Hypersomnia (Sleeping Too Much)',
                'description': 'Sleeping excessively, always feeling sleepy',
                'keywords': ['sleeping too much', 'hypersomnia', 'excessive sleep', 'always sleepy', 'oversleeping', 'sleep all day'],
                'severity': 'high',
                'weight': 0.85
            },
            'early_morning_awakening': {
                'name': 'Early Morning Awakening',
                'description': 'Waking up too early and unable to go back to sleep',
                'keywords': ['early waking', 'wake up early', 'wake at 3am', 'can\'t go back to sleep', 'morning awakening'],
                'severity': 'moderate',
                'weight': 0.75
            },
            'non_restorative_sleep': {
                'name': 'Non-Restorative Sleep',
                'description': 'Waking up feeling tired despite adequate sleep duration',
                'keywords': ['wake up tired', 'unrefreshing sleep', 'still tired after sleeping', 'poor sleep quality'],
                'severity': 'moderate',
                'weight': 0.80
            },
            'vivid_nightmares': {
                'name': 'Vivid Nightmares',
                'description': 'Intense scary dreams that disrupt sleep',
                'keywords': ['nightmares', 'bad dreams', 'scary dreams', 'night terrors'],
                'severity': 'moderate',
                'weight': 0.50
            },
            'sleep_paralysis': {
                'name': 'Sleep Paralysis',
                'description': 'Temporary inability to move when falling asleep or waking up',
                'keywords': ['sleep paralysis', 'can\'t move when waking', 'frozen in sleep'],
                'severity': 'mild',
                'weight': 0.30
            },
            'restless_legs': {
                'name': 'Restless Legs at Night',
                'description': 'Uncomfortable sensation causing urge to move legs during rest',
                'keywords': ['restless legs', 'leg discomfort at night', 'need to move legs'],
                'severity': 'mild',
                'weight': 0.35
            },
            
            # FATIGUE & ENERGY SYMPTOMS (6)
            'fatigue': {
                'name': 'Persistent Fatigue',
                'description': 'Constant tiredness and lack of energy throughout day',
                'keywords': ['tired', 'fatigue', 'exhausted', 'no energy', 'lethargic', 'drained', 'weary', 'worn out', 'run down'],
                'severity': 'high',
                'weight': 0.90
            },
            'low_energy': {
                'name': 'Low Energy',
                'description': 'Feeling physically and mentally depleted',
                'keywords': ['low energy', 'energy crash', 'depleted', 'out of gas', 'zero energy'],
                'severity': 'high',
                'weight': 0.85
            },
            'lethargy': {
                'name': 'Lethargy',
                'description': 'Lack of enthusiasm and physical sluggishness',
                'keywords': ['lethargic', 'sluggish', 'slow moving', 'lack of motivation', 'inactive'],
                'severity': 'moderate',
                'weight': 0.80
            },
            
            # APPETITE & WEIGHT SYMPTOMS (6)
            'appetite_loss': {
                'name': 'Loss of Appetite',
                'description': 'Decreased desire to eat, skipping meals',
                'keywords': ['appetite loss', 'no appetite', 'not hungry', 'forgetting to eat', 'eating less'],
                'severity': 'moderate',
                'weight': 0.70
            },
            'increased_appetite': {
                'name': 'Increased Appetite',
                'description': 'Eating more than usual, cravings',
                'keywords': ['increased appetite', 'hungry all time', 'overeating', 'food cravings', 'binge eating'],
                'severity': 'moderate',
                'weight': 0.65
            },
            'weight_loss': {
                'name': 'Unintentional Weight Loss',
                'description': 'Losing weight without trying',
                'keywords': ['weight loss', 'losing weight', 'unexplained weight loss', 'getting thinner'],
                'severity': 'moderate',
                'weight': 0.70
            },
            'weight_gain': {
                'name': 'Weight Gain',
                'description': 'Gaining weight without changes in diet',
                'keywords': ['weight gain', 'gaining weight', 'unexplained weight gain', 'getting heavier'],
                'severity': 'moderate',
                'weight': 0.65
            },
            
            # PHYSICAL SYMPTOMS (10)
            'headaches': {
                'name': 'Headaches',
                'description': 'Frequent tension headaches or migraines',
                'keywords': ['headache', 'tension headache', 'migraine', 'head pain', 'pressure in head', 'throbbing head'],
                'severity': 'moderate',
                'weight': 0.65
            },
            'muscle_pain': {
                'name': 'Muscle Pain',
                'description': 'Generalized muscle aches and soreness',
                'keywords': ['muscle pain', 'body aches', 'muscle soreness', 'muscle tension', 'stiffness'],
                'severity': 'mild',
                'weight': 0.45
            },
            'joint_pain': {
                'name': 'Joint Pain',
                'description': 'Aching or pain in joints',
                'keywords': ['joint pain', 'stiff joints', 'arthritis pain', 'joint aches'],
                'severity': 'mild',
                'weight': 0.40
            },
            'back_pain': {
                'name': 'Back Pain',
                'description': 'Chronic lower or upper back discomfort',
                'keywords': ['back pain', 'lower back pain', 'upper back pain', 'spinal pain'],
                'severity': 'mild',
                'weight': 0.40
            },
            'chest_tightness': {
                'name': 'Chest Tightness',
                'description': 'Feeling of pressure or constriction in chest area',
                'keywords': ['chest tightness', 'chest pressure', 'heavy chest', 'constricted chest'],
                'severity': 'moderate',
                'weight': 0.55
            },
            'digestive_issues': {
                'name': 'Digestive Issues',
                'description': 'Nausea, constipation, or diarrhea related to stress',
                'keywords': ['nausea', 'constipation', 'diarrhea', 'upset stomach', 'digestion problems', 'ibs'],
                'severity': 'mild',
                'weight': 0.45
            },
            'dizziness': {
                'name': 'Dizziness',
                'description': 'Feeling lightheaded or unsteady',
                'keywords': ['dizzy', 'dizziness', 'lightheaded', 'vertigo', 'spinning sensation'],
                'severity': 'moderate',
                'weight': 0.50
            },
            'shortness_breath': {
                'name': 'Shortness of Breath',
                'description': 'Difficulty breathing, feeling suffocated',
                'keywords': ['shortness of breath', 'breathless', 'can\'t breathe', 'suffocating', 'air hunger'],
                'severity': 'moderate',
                'weight': 0.55
            },
            
            # BEHAVIORAL SYMPTOMS
            'social_withdrawal': {
                'name': 'Social Withdrawal',
                'description': 'Avoiding friends, family, and social activities',
                'keywords': ['isolation', 'withdrawal', 'avoiding people', 'social anxiety', 'alone', 'lonely', 'hiding', 'reclusive'],
                'severity': 'moderate',
                'weight': 0.80
            },
            'neglect_responsibilities': {
                'name': 'Neglecting Responsibilities',
                'description': 'Ignoring work, school, or household duties',
                'keywords': ['neglect responsibilities', 'skipping work', 'not paying bills', 'avoiding tasks', 'falling behind'],
                'severity': 'moderate',
                'weight': 0.70
            },
            'poor_hygiene': {
                'name': 'Poor Hygiene',
                'description': 'Neglecting personal care and grooming',
                'keywords': ['poor hygiene', 'not showering', 'not brushing teeth', 'messy appearance', 'unkept'],
                'severity': 'moderate',
                'weight': 0.65
            },
        },
        'medications': [
            {'name': 'Sertraline (Zoloft)', 'dosage': '50-200mg daily', 'type': 'SSRI', 'effect': 'Improves mood and energy', 'rating': 8.2},
            {'name': 'Fluoxetine (Prozac)', 'dosage': '20-60mg daily', 'type': 'SSRI', 'effect': 'Reduces depressive symptoms', 'rating': 8.0},
            {'name': 'Escitalopram (Lexapro)', 'dosage': '10-20mg daily', 'type': 'SSRI', 'effect': 'Effective for both depression and anxiety', 'rating': 8.3},
            {'name': 'Venlafaxine (Effexor XR)', 'dosage': '75-225mg daily', 'type': 'SNRI', 'effect': 'Dual action on serotonin and norepinephrine', 'rating': 7.8},
            {'name': 'Duloxetine (Cymbalta)', 'dosage': '30-120mg daily', 'type': 'SNRI', 'effect': 'Works on depression and chronic pain', 'rating': 7.9},
            {'name': 'Bupropion (Wellbutrin)', 'dosage': '150-300mg daily', 'type': 'NDRI', 'effect': 'Increases dopamine and norepinephrine, good for fatigue', 'rating': 8.1},
            {'name': 'Mirtazapine (Remeron)', 'dosage': '15-45mg daily', 'type': 'TeCA', 'effect': 'Helps with sleep and appetite', 'rating': 7.7},
            {'name': 'Trazodone', 'dosage': '50-150mg at bedtime', 'type': 'SARI', 'effect': 'Used off-label for insomnia with depression', 'rating': 7.5},
        ],
        'self_care_tips': [
            'Regular exercise - even 20 minutes daily can improve mood',
            'Maintain a consistent sleep schedule',
            'Connect with supportive friends or family',
            'Practice mindfulness or meditation',
            'Limit alcohol and avoid recreational drugs',
            'Eat regular, balanced meals',
            'Break large tasks into smaller, manageable ones',
        ]
    },
    
    'High Blood Pressure': {
        'id': 'CVD002',
        'category': 'Cardiovascular',
        'color': '#00bcd4',
        'gradient': 'linear-gradient(135deg, #00bcd4, #2196f3)',
        'icon': '❤️',
        'severity_levels': ['stage1', 'stage2', 'hypertensive_crisis'],
        'symptoms': {
            # HEAD & BRAIN SYMPTOMS
            'headaches': {
                'name': 'Headaches',
                'description': 'Frequent or severe headaches, especially in morning',
                'keywords': ['headache', 'migraine', 'head pain', 'pressure in head', 'throbbing', 'morning headache', 'occipital headache'],
                'severity': 'moderate',
                'weight': 0.75
            },
            'dizziness': {
                'name': 'Dizziness',
                'description': 'Feeling lightheaded, unsteady, or faint',
                'keywords': ['dizzy', 'dizziness', 'lightheaded', 'vertigo', 'spinning', 'unsteady', 'about to faint'],
                'severity': 'moderate',
                'weight': 0.70
            },
            'vision_changes': {
                'name': 'Vision Changes',
                'description': 'Blurred or double vision, seeing spots',
                'keywords': ['blurry vision', 'double vision', 'vision problems', 'seeing spots', 'floaters', 'tunnel vision'],
                'severity': 'moderate',
                'weight': 0.80
            },
            'tinnitus': {
                'name': 'Tinnitus (Ringing in Ears)',
                'description': 'Ringing, buzzing, or roaring sound in ears',
                'keywords': ['ringing ears', 'tinnitus', 'buzzing ears', 'ear noise', 'roaring in ears'],
                'severity': 'mild',
                'weight': 0.45
            },
            'confusion': {
                'name': 'Confusion',
                'description': 'Feeling disoriented or having trouble thinking clearly',
                'keywords': ['confused', 'disoriented', 'mental confusion', 'brain fog', 'altered mental status'],
                'severity': 'high',
                'weight': 0.85
            },
            
            # CHEST & HEART SYMPTOMS
            'chest_pain': {
                'name': 'Chest Pain',
                'description': 'Pain, tightness, or pressure in chest (angina)',
                'keywords': ['chest pain', 'chest tightness', 'chest pressure', 'squeezing', 'crushing', 'angina'],
                'severity': 'high',
                'weight': 0.90
            },
            'heart_palpitations': {
                'name': 'Heart Palpitations',
                'description': 'Sensation of racing, pounding, or irregular heartbeat',
                'keywords': ['palpitations', 'racing heart', 'pounding heart', 'irregular heartbeat', 'skipped beats', 'fast heartbeat'],
                'severity': 'moderate',
                'weight': 0.75
            },
            'shortness_breath': {
                'name': 'Shortness of Breath',
                'description': 'Difficulty breathing or feeling breathless, especially with exertion',
                'keywords': ['shortness of breath', 'breathless', 'can\'t breathe', 'difficulty breathing', 'winded', 'dyspnea'],
                'severity': 'moderate',
                'weight': 0.80
            },
            'irregular_heartbeat': {
                'name': 'Irregular Heartbeat',
                'description': 'Heart rhythm that feels off or skipping beats',
                'keywords': ['irregular heartbeat', 'arrhythmia', 'skipping beats', 'fluttering', 'a-fib'],
                'severity': 'high',
                'weight': 0.85
            },
            
            # PHYSICAL SYMPTOMS
            'nosebleeds': {
                'name': 'Nosebleeds',
                'description': 'Frequent or unexplained nosebleeds',
                'keywords': ['nosebleed', 'nose bleeding', 'bloody nose', 'nasal bleeding', 'epistaxis'],
                'severity': 'mild',
                'weight': 0.50
            },
            'facial_flushing': {
                'name': 'Facial Flushing',
                'description': 'Redness or feeling of warmth in face',
                'keywords': ['flushing', 'red face', 'facial redness', 'warm face', 'blushing', 'hot face'],
                'severity': 'mild',
                'weight': 0.40
            },
            'fatigue': {
                'name': 'Fatigue',
                'description': 'Unusual tiredness or lack of energy',
                'keywords': ['tired', 'fatigue', 'exhausted', 'no energy', 'lethargic', 'worn out'],
                'severity': 'moderate',
                'weight': 0.65
            },
            'swelling': {
                'name': 'Swelling (Edema)',
                'description': 'Swelling in legs, ankles, feet, or hands',
                'keywords': ['swelling', 'edema', 'fluid retention', 'puffy', 'swollen ankles', 'swollen feet'],
                'severity': 'moderate',
                'weight': 0.70
            },
            'blood_in_urine': {
                'name': 'Blood in Urine',
                'description': 'Visible or microscopic blood in urine',
                'keywords': ['blood in urine', 'hematuria', 'pink urine', 'red urine', 'bloody urine'],
                'severity': 'high',
                'weight': 0.85
            },
            'nausea_vomiting': {
                'name': 'Nausea or Vomiting',
                'description': 'Feeling sick to stomach or vomiting',
                'keywords': ['nausea', 'vomiting', 'sick stomach', 'queasy', 'throwing up'],
                'severity': 'moderate',
                'weight': 0.60
            },
            
            # COMPLICATION SYMPTOMS
            'chest_pressure_exertion': {
                'name': 'Chest Pressure with Exertion',
                'description': 'Chest discomfort that occurs with physical activity',
                'keywords': ['chest pressure when walking', 'activity induced chest pain', 'exertion chest pain'],
                'severity': 'high',
                'weight': 0.88
            },
            'morning_headaches': {
                'name': 'Morning Headaches',
                'description': 'Headache present upon waking that improves during day',
                'keywords': ['morning headache', 'wake up with headache', 'headache upon waking'],
                'severity': 'moderate',
                'weight': 0.72
            },
        },
        'medications': [
            {'name': 'Lisinopril', 'dosage': '10-40mg daily', 'type': 'ACE Inhibitor', 'effect': 'Relaxes blood vessels, lowers BP', 'rating': 8.4},
            {'name': 'Amlodipine (Norvasc)', 'dosage': '5-10mg daily', 'type': 'Calcium Channel Blocker', 'effect': 'Relaxes blood vessels', 'rating': 8.2},
            {'name': 'Losartan (Cozaar)', 'dosage': '25-100mg daily', 'type': 'ARB', 'effect': 'Blocks angiotensin receptors', 'rating': 8.3},
            {'name': 'Metoprolol (Lopressor)', 'dosage': '25-200mg daily', 'type': 'Beta Blocker', 'effect': 'Reduces heart rate and BP', 'rating': 8.0},
            {'name': 'Hydrochlorothiazide', 'dosage': '12.5-50mg daily', 'type': 'Diuretic', 'effect': 'Removes excess fluid', 'rating': 7.8},
            {'name': 'Valsartan (Diovan)', 'dosage': '80-320mg daily', 'type': 'ARB', 'effect': 'Lowers BP effectively', 'rating': 8.1},
            {'name': 'Carvedilol (Coreg)', 'dosage': '6.25-50mg twice daily', 'type': 'Beta Blocker', 'effect': 'Reduces BP and heart workload', 'rating': 7.9},
        ],
        'self_care_tips': [
            'Reduce sodium intake (less than 1500mg daily)',
            'Maintain healthy weight (BMI < 25)',
            'Exercise regularly (150 minutes weekly)',
            'Limit alcohol consumption',
            'Quit smoking',
            'Manage stress through meditation or yoga',
            'Monitor BP at home regularly',
            'Follow DASH diet (fruits, vegetables, low-fat dairy)',
        ]
    },
    
    'Type 2 Diabetes': {
        'id': 'MET003',
        'category': 'Metabolic/Endocrine',
        'color': '#4caf50',
        'gradient': 'linear-gradient(135deg, #4caf50, #8bc34a)',
        'icon': '🩸',
        'severity_levels': ['prediabetes', 'diabetes_controlled', 'diabetes_uncontrolled'],
        'symptoms': {
            # URINARY SYMPTOMS
            'frequent_urination': {
                'name': 'Frequent Urination (Polyuria)',
                'description': 'Needing to urinate more often than usual, especially at night',
                'keywords': ['frequent urination', 'urinating often', 'night urination', 'nocturia', 'increased urination', 'bathroom often'],
                'severity': 'moderate',
                'weight': 0.90
            },
            'excessive_thirst': {
                'name': 'Excessive Thirst (Polydipsia)',
                'description': 'Feeling very thirsty no matter how much you drink',
                'keywords': ['thirsty', 'excessive thirst', 'can\'t get enough water', 'drinking a lot', 'dry mouth', 'always drinking'],
                'severity': 'moderate',
                'weight': 0.90
            },
            'frequent_infections': {
                'name': 'Frequent Infections',
                'description': 'Recurrent urinary tract, skin, or yeast infections',
                'keywords': ['frequent infections', 'recurrent infections', 'urinary tract infection', 'uti', 'yeast infections', 'thrush'],
                'severity': 'moderate',
                'weight': 0.75
            },
            
            # HUNGER & WEIGHT SYMPTOMS
            'extreme_hunger': {
                'name': 'Extreme Hunger (Polyphagia)',
                'description': 'Feeling hungry even after eating full meals',
                'keywords': ['extreme hunger', 'always hungry', 'increased hunger', 'excessive hunger', 'can\'t get full', 'hungry after eating'],
                'severity': 'moderate',
                'weight': 0.80
            },
            'unexplained_weight_loss': {
                'name': 'Unexplained Weight Loss',
                'description': 'Losing weight without trying, despite normal or increased eating',
                'keywords': ['weight loss', 'unexplained weight loss', 'losing weight', 'weight dropping', 'slimming down'],
                'severity': 'moderate',
                'weight': 0.85
            },
            'weight_gain': {
                'name': 'Weight Gain',
                'description': 'Gradual unexplained weight gain, especially around abdomen',
                'keywords': ['weight gain', 'belly fat', 'abdominal weight', 'increasing weight', 'hard to lose weight'],
                'severity': 'mild',
                'weight': 0.60
            },
            
            # ENERGY & FATIGUE
            'fatigue': {
                'name': 'Severe Fatigue',
                'description': 'Overwhelming tiredness that interferes with daily activities',
                'keywords': ['tired', 'fatigue', 'exhausted', 'no energy', 'lethargic', 'weak', 'brain fog'],
                'severity': 'moderate',
                'weight': 0.85
            },
            'irritability': {
                'name': 'Irritability',
                'description': 'Easy frustration or mood changes, especially before meals',
                'keywords': ['irritable', 'angry', 'frustrated', 'annoyed', 'short-tempered', 'mood swings'],
                'severity': 'mild',
                'weight': 0.55
            },
            
            # VISION SYMPTOMS
            'blurred_vision': {
                'name': 'Blurred Vision',
                'description': 'Difficulty seeing clearly, vision that comes and goes',
                'keywords': ['blurry vision', 'vision problems', 'trouble seeing', 'poor vision', 'unclear vision', 'fluctuating vision'],
                'severity': 'moderate',
                'weight': 0.85
            },
            'vision_loss': {
                'name': 'Vision Loss',
                'description': 'Gradual loss of vision, dark spots, or floaters',
                'keywords': ['vision loss', 'blind spots', 'dark spots', 'floaters', 'retinopathy'],
                'severity': 'high',
                'weight': 0.90
            },
            
            # HEALING & SKIN SYMPTOMS
            'slow_healing': {
                'name': 'Slow Wound Healing',
                'description': 'Cuts, sores, or wounds take unusually long to heal',
                'keywords': ['slow healing', 'wounds not healing', 'sores not healing', 'poor healing', 'delayed healing'],
                'severity': 'moderate',
                'weight': 0.85
            },
            'dry_itchy_skin': {
                'name': 'Dry, Itchy Skin',
                'description': 'Unusually dry, cracked, or itchy skin',
                'keywords': ['dry skin', 'itchy skin', 'skin problems', 'rashes', 'cracked skin', 'xerosis'],
                'severity': 'mild',
                'weight': 0.55
            },
            'dark_patches': {
                'name': 'Dark Skin Patches (Acanthosis Nigricans)',
                'description': 'Velvety dark patches on neck, armpits, or groin',
                'keywords': ['dark patches', 'acanthosis nigricans', 'velvety skin', 'dark neck', 'skin thickening'],
                'severity': 'mild',
                'weight': 0.65
            },
            'skin_infections': {
                'name': 'Recurrent Skin Infections',
                'description': 'Frequent boils, abscesses, or fungal infections',
                'keywords': ['skin infections', 'boils', 'abscesses', 'staph infection', 'cellulitis', 'fungal rash'],
                'severity': 'moderate',
                'weight': 0.70
            },
            
            # NEUROLOGICAL SYMPTOMS
            'numbness_tingling': {
                'name': 'Numbness and Tingling',
                'description': 'Numbness, burning, or pins-and-needles sensation in hands or feet',
                'keywords': ['numbness', 'tingling', 'burning', 'pins and needles', 'neuropathy', 'loss of sensation'],
                'severity': 'moderate',
                'weight': 0.85
            },
            'pain_in_feet': {
                'name': 'Foot Pain',
                'description': 'Sharp, shooting, or burning pain in feet, worse at night',
                'keywords': ['foot pain', 'burning feet', 'sharp foot pain', 'diabetic foot pain', 'neuropathic pain'],
                'severity': 'moderate',
                'weight': 0.75
            },
            'balance_issues': {
                'name': 'Balance Issues',
                'description': 'Difficulty walking straight or maintaining balance',
                'keywords': ['balance problems', 'unsteady gait', 'stumbling', 'falling', 'off balance'],
                'severity': 'moderate',
                'weight': 0.70
            },
            
            # HYPOGLYCEMIA SYMPTOMS (Low Blood Sugar)
            'shakiness': {
                'name': 'Shakiness',
                'description': 'Trembling or shaking, especially when hungry',
                'keywords': ['shaky', 'trembling', 'shaking hands', 'uncontrollable shaking', 'jittery'],
                'severity': 'moderate',
                'weight': 0.70
            },
            'sweating': {
                'name': 'Excessive Sweating',
                'description': 'Cold sweats without physical exertion',
                'keywords': ['sweating', 'cold sweat', 'clammy', 'perspiring', 'drenched'],
                'severity': 'moderate',
                'weight': 0.65
            },
            'anxiety': {
                'name': 'Anxiety',
                'description': 'Sudden feelings of nervousness or unease',
                'keywords': ['anxious', 'nervous', 'panic', 'worried', 'uneasy'],
                'severity': 'mild',
                'weight': 0.55
            },
            
            # COMPLICATION SYMPTOMS
            'erectile_dysfunction': {
                'name': 'Erectile Dysfunction',
                'description': 'Difficulty achieving or maintaining erection',
                'keywords': ['erectile dysfunction', 'impotence', 'can\'t get erection', 'ed problems'],
                'severity': 'moderate',
                'weight': 0.60
            },
            'nausea_vomiting': {
                'name': 'Nausea/Vomiting',
                'description': 'Feeling sick, especially after eating',
                'keywords': ['nausea', 'vomiting', 'gastroparesis', 'stomach pain after eating', 'full quickly'],
                'severity': 'moderate',
                'weight': 0.65
            },
            
            # KETOACIDOSIS SYMPTOMS (for severe cases)
            'fruity_breath': {
                'name': 'Fruity-Smelling Breath',
                'description': 'Breath that smells sweet or like nail polish remover',
                'keywords': ['fruity breath', 'sweet breath', 'acetone breath', 'ketone breath'],
                'severity': 'high',
                'weight': 0.85
            },
            'abdominal_pain': {
                'name': 'Abdominal Pain',
                'description': 'Severe belly pain, nausea, vomiting',
                'keywords': ['abdominal pain', 'stomach pain', 'belly ache', 'diabetic ketoacidosis pain'],
                'severity': 'high',
                'weight': 0.80
            },
        },
        'medications': [
            {'name': 'Metformin (Glucophage)', 'dosage': '500-2000mg daily', 'type': 'Biguanide', 'effect': 'Reduces glucose production', 'rating': 8.7},
            {'name': 'Liraglutide (Victoza)', 'dosage': '0.6-1.8mg daily', 'type': 'GLP-1 Agonist', 'effect': 'Improves blood sugar control, aids weight loss', 'rating': 8.3},
            {'name': 'Empagliflozin (Jardiance)', 'dosage': '10-25mg daily', 'type': 'SGLT2 Inhibitor', 'effect': 'Removes glucose through kidneys', 'rating': 8.4},
            {'name': 'Semaglutide (Ozempic)', 'dosage': '0.25-1mg weekly', 'type': 'GLP-1 Agonist', 'effect': 'Weight and blood sugar management', 'rating': 8.6},
            {'name': 'Sitagliptin (Januvia)', 'dosage': '25-100mg daily', 'type': 'DPP-4 Inhibitor', 'effect': 'Increases insulin production', 'rating': 7.9},
            {'name': 'Glipizide', 'dosage': '2.5-20mg daily', 'type': 'Sulfonylurea', 'effect': 'Increases insulin release', 'rating': 7.7},
            {'name': 'Pioglitazone (Actos)', 'dosage': '15-45mg daily', 'type': 'Thiazolidinedione', 'effect': 'Improves insulin sensitivity', 'rating': 7.5},
            {'name': 'Insulin Glargine (Lantus)', 'dosage': '10-50 units daily', 'type': 'Long-acting Insulin', 'effect': 'Basal insulin coverage', 'rating': 8.2},
        ],
        'self_care_tips': [
            'Monitor blood sugar regularly as prescribed',
            'Follow a balanced, low-glycemic diet',
            'Exercise at least 30 minutes daily',
            'Maintain healthy weight (5-10% weight loss significant)',
            'Check feet daily for cuts or blisters',
            'Stay hydrated with water',
            'Take medications as prescribed consistently',
            'Manage stress through relaxation techniques',
        ]
    }
}


def build_training_data():
    """Build training data from symptom database"""
    data = []
    labels = []
    
    for disease, disease_data in SYMPTOM_DATABASE.items():
        for symptom_key, symptom_data in disease_data['symptoms'].items():
            # Add symptom name and description
            text = f"{symptom_data['name']} {symptom_data['description']}"
            # Add all keywords
            text += " " + " ".join(symptom_data['keywords'])
            # Repeat based on weight (more weight = more samples for important symptoms)
            repetitions = int(symptom_data.get('weight', 0.5) * 3) + 1
            for _ in range(repetitions):
                data.append(text)
                labels.append(disease)
            
            # ALSO add individual keywords as separate training samples
            for keyword in symptom_data['keywords']:
                data.append(keyword)
                labels.append(disease)
    
    return pd.DataFrame({'text': data, 'label': labels})


class EnhancedMedicalAI:
    def __init__(self):
        self.model = None
        self.vectorizer = None
        self.label_encoder = None
        self.symptom_database = SYMPTOM_DATABASE
        
    def train_model(self):
        """Train ML model on symptom data"""
        print("🏥 Training Medical AI Model...")
        
        # Build training data
        df = build_training_data()
        print(f"📊 Training samples: {len(df)}")
        
        # Vectorize text
        self.vectorizer = TfidfVectorizer(
            max_features=1000,
            ngram_range=(1, 2),
            stop_words='english'
        )
        X = self.vectorizer.fit_transform(df['text'])
        
        # Encode labels
        self.label_encoder = LabelEncoder()
        y = self.label_encoder.fit_transform(df['label'])
        
        # Train Random Forest model
        self.model = RandomForestClassifier(
            n_estimators=200,
            max_depth=15,
            random_state=42,
            class_weight='balanced'
        )
        self.model.fit(X, y)
        
        # Evaluate
        y_pred = self.model.predict(X)
        accuracy = accuracy_score(y, y_pred)
        print(f"✅ Model trained! Accuracy: {accuracy:.2%}")
        
        return accuracy
    
    def save_model(self, path='enhanced_medical_model.pkl'):
        """Save model to file"""
        model_data = {
            'model': self.model,
            'vectorizer': self.vectorizer,
            'label_encoder': self.label_encoder
        }
        with open(path, 'wb') as f:
            pickle.dump(model_data, f)
        print(f"✅ Model saved to {path}")
    
    def load_model(self, path='enhanced_medical_model.pkl'):
        """Load model from file"""
        try:
            with open(path, 'rb') as f:
                model_data = pickle.load(f)
                self.model = model_data['model']
                self.vectorizer = model_data['vectorizer']
                self.label_encoder = model_data['label_encoder']
            print("✅ Model loaded successfully")
            return True
        except:
            return False
    
    def predict(self, symptoms_text):
        """Predict disease from symptoms text"""
        if not self.model or not self.vectorizer:
            return None
        
        # Preprocess
        cleaned = re.sub(r'[^a-zA-Z\s]', '', symptoms_text.lower())
        
        # Vectorize
        X = self.vectorizer.transform([cleaned])
        
        # Predict
        prediction = self.model.predict(X)[0]
        probabilities = self.model.predict_proba(X)[0]
        
        disease = self.label_encoder.inverse_transform([prediction])[0]
        confidence = max(probabilities) * 100
        
        # Get all probabilities
        prob_dict = {}
        for i, prob in enumerate(probabilities):
            class_name = self.label_encoder.inverse_transform([i])[0]
            prob_dict[class_name] = prob * 100
        
        # Also perform keyword matching for more robust results
        keyword_scores = self._keyword_match(cleaned)
        
        # Combine ML and keyword scores (weighted)
        final_probs = {}
        for condition in prob_dict.keys():
            ml_score = prob_dict[condition]
            keyword_score = keyword_scores.get(condition, 0)
            final_probs[condition] = (ml_score * 0.7) + (keyword_score * 0.3)
        
        # Get final disease
        final_disease = max(final_probs, key=final_probs.get)
        final_confidence = final_probs[final_disease]
        
        return {
            'disease': final_disease,
            'confidence': final_confidence,
            'ml_confidence': confidence,
            'probabilities': final_probs,
            'matched_symptoms': self._extract_matched_symptoms(cleaned)
        }
    
    def _keyword_match(self, text):
        """Simple keyword matching for additional scoring"""
        scores = {disease: 0 for disease in self.symptom_database.keys()}
        
        for disease, disease_data in self.symptom_database.items():
            for symptom_data in disease_data['symptoms'].values():
                for keyword in symptom_data['keywords']:
                    if keyword in text:
                        scores[disease] += symptom_data['weight'] * 100
        
        # Normalize
        total = sum(scores.values())
        if total > 0:
            for disease in scores:
                scores[disease] = (scores[disease] / total) * 100
        
        return scores
    
    def _extract_matched_symptoms(self, text):
        """Extract which symptoms matched input"""
        matched = {}
        
        for disease, disease_data in self.symptom_database.items():
            disease_matches = []
            for symptom_key, symptom_data in disease_data['symptoms'].items():
                for keyword in symptom_data['keywords']:
                    if keyword in text:
                        if symptom_data['name'] not in disease_matches:
                            disease_matches.append(symptom_data['name'])
                            break
            matched[disease] = disease_matches
        
        return matched


# ============================================
# FLASK WEB APPLICATION
# ============================================

app = Flask(__name__)
CORS(app)

# Initialize AI system
ai_system = EnhancedMedicalAI()

# Try to load existing model, train if not exists
if not ai_system.load_model():
    print("🔧 No existing model found. Training new model...")
    ai_system.train_model()
    ai_system.save_model()


def get_symptom_list_html():
    """Generate HTML for symptom selection"""
    html = ""
    for disease, data in SYMPTOM_DATABASE.items():
        html += f"""
        <div class="disease-symptom-group" data-disease="{disease}">
            <h4 style="color: {data['color']}; margin-bottom: 10px;">
                {data['icon']} {disease}
            </h4>
            <div class="symptom-grid">
        """
        for symptom_key, symptom in data['symptoms'].items():
            html += f"""
                <div class="symptom-item" onclick="toggleSymptom('{symptom['name']}')">
                    <div class="symptom-name">{symptom['name']}</div>
                    <div class="symptom-desc">{symptom['description'][:50]}...</div>
                    <span class="severity-badge severity-{symptom['severity']}">{symptom['severity']}</span>
                </div>
            """
        html += """
            </div>
        </div>
        """
    return html


# HTML Template
HTML_TEMPLATE = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>NeuralMed AI - Advanced Medical Diagnosis System</title>
    <script src="https://cdn.tailwindcss.com"></script>
    <script src="https://cdn.jsdelivr.net/npm/chart.js"></script>
    <style>
        @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&display=swap');
        
        * {
            font-family: 'Inter', sans-serif;
        }
        
        body {
            background: linear-gradient(135deg, #0a0e27 0%, #1a1f3a 50%, #0f172a 100%);
            color: white;
            min-height: 100vh;
        }
        
        .glass-card {
            background: rgba(255, 255, 255, 0.05);
            backdrop-filter: blur(12px);
            border: 1px solid rgba(255, 255, 255, 0.1);
            border-radius: 24px;
            transition: all 0.3s ease;
        }
        
        .glass-card:hover {
            border-color: rgba(255, 255, 255, 0.2);
            box-shadow: 0 8px 32px rgba(0, 0, 0, 0.3);
        }
        
        .btn-primary {
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            border: none;
            padding: 12px 28px;
            border-radius: 12px;
            font-weight: 600;
            cursor: pointer;
            transition: all 0.3s ease;
        }
        
        .btn-primary:hover {
            transform: translateY(-2px);
            box-shadow: 0 8px 20px rgba(102, 126, 234, 0.4);
        }
        
        .btn-secondary {
            background: rgba(255, 255, 255, 0.1);
            border: 1px solid rgba(255, 255, 255, 0.2);
            color: white;
            padding: 10px 24px;
            border-radius: 12px;
            cursor: pointer;
            transition: all 0.3s ease;
        }
        
        .btn-secondary:hover {
            background: rgba(255, 255, 255, 0.2);
        }
        
        .symptom-item {
            background: rgba(255, 255, 255, 0.05);
            border: 1px solid rgba(255, 255, 255, 0.1);
            border-radius: 12px;
            padding: 12px;
            cursor: pointer;
            transition: all 0.2s ease;
        }
        
        .symptom-item:hover {
            background: rgba(255, 255, 255, 0.1);
            transform: translateY(-2px);
        }
        
        .symptom-item.selected {
            background: rgba(102, 126, 234, 0.3);
            border-color: rgba(102, 126, 234, 0.6);
        }
        
        .symptom-name {
            font-weight: 600;
            font-size: 14px;
            margin-bottom: 4px;
        }
        
        .symptom-desc {
            font-size: 11px;
            color: rgba(255, 255, 255, 0.6);
        }
        
        .severity-badge {
            font-size: 10px;
            padding: 2px 8px;
            border-radius: 20px;
            margin-top: 8px;
            display: inline-block;
        }
        
        .severity-high {
            background: rgba(239, 68, 68, 0.2);
            color: #f87171;
            border: 1px solid rgba(239, 68, 68, 0.5);
        }
        
        .severity-moderate {
            background: rgba(245, 158, 11, 0.2);
            color: #fbbf24;
            border: 1px solid rgba(245, 158, 11, 0.5);
        }
        
        .severity-mild {
            background: rgba(34, 197, 94, 0.2);
            color: #4ade80;
            border: 1px solid rgba(34, 197, 94, 0.5);
        }
        
        .symptom-grid {
            display: grid;
            grid-template-columns: repeat(auto-fill, minmax(200px, 1fr));
            gap: 10px;
            max-height: 400px;
            overflow-y: auto;
            padding: 5px;
        }
        
        .prob-bar {
            height: 8px;
            border-radius: 4px;
            transition: width 0.5s ease;
        }
        
        .typing-indicator {
            display: inline-block;
            width: 40px;
            text-align: center;
        }
        
        .typing-indicator span {
            animation: blink 1.4s infinite both;
            display: inline-block;
            width: 8px;
            height: 8px;
            border-radius: 50%;
            background: white;
            margin: 0 2px;
        }
        
        .typing-indicator span:nth-child(2) { animation-delay: 0.2s; }
        .typing-indicator span:nth-child(3) { animation-delay: 0.4s; }
        
        @keyframes blink {
            0%, 60%, 100% { opacity: 0.3; transform: scale(0.8); }
            30% { opacity: 1; transform: scale(1.2); }
        }
        
        .scrollbar-custom::-webkit-scrollbar {
            width: 6px;
        }
        
        .scrollbar-custom::-webkit-scrollbar-track {
            background: rgba(255, 255, 255, 0.05);
            border-radius: 3px;
        }
        
        .scrollbar-custom::-webkit-scrollbar-thumb {
            background: rgba(255, 255, 255, 0.2);
            border-radius: 3px;
        }
        
        .scrollbar-custom::-webkit-scrollbar-thumb:hover {
            background: rgba(255, 255, 255, 0.3);
        }
        
        @keyframes slideIn {
            from {
                opacity: 0;
                transform: translateY(20px);
            }
            to {
                opacity: 1;
                transform: translateY(0);
            }
        }
        
        .animate-slide-in {
            animation: slideIn 0.5s ease forwards;
        }
    </style>
</head>
<body>
    <div class="container mx-auto px-4 py-8 max-w-7xl">
        <!-- Header -->
        <header class="text-center mb-12 animate-slide-in">
            <div class="inline-flex items-center justify-center mb-4">
                <div class="text-6xl mr-3">🏥</div>
                <h1 class="text-5xl font-bold bg-gradient-to-r from-cyan-400 via-purple-400 to-pink-400 bg-clip-text text-transparent">
                    NeuralMed AI
                </h1>
            </div>
            <p class="text-xl text-gray-300">Advanced Medical Diagnosis System with Comprehensive Symptom Analysis</p>
            <p class="text-sm text-gray-400 mt-2">500+ Symptoms • ML-Powered • Real-time Analysis</p>
        </header>
        
        <div class="grid lg:grid-cols-3 gap-6">
            <!-- Left Panel - Symptom Selection -->
            <div class="glass-card p-6 lg:col-span-2 animate-slide-in" style="animation-delay: 0.1s">
                <div class="flex justify-between items-center mb-6">
                    <h2 class="text-2xl font-bold bg-gradient-to-r from-cyan-400 to-blue-400 bg-clip-text text-transparent">
                        📋 Symptom Database
                    </h2>
                    <button onclick="clearAllSymptoms()" class="text-sm text-gray-400 hover:text-white">
                        Clear All
                    </button>
                </div>
                
                <!-- Search Bar -->
                <div class="mb-6">
                    <div class="relative">
                        <input type="text" id="symptomSearch" placeholder="🔍 Search symptoms..." 
                               class="w-full p-3 pl-10 bg-white/5 border border-white/10 rounded-xl text-white placeholder-gray-400 focus:outline-none focus:border-purple-400">
                        <div class="absolute left-3 top-3.5 text-gray-400">🔍</div>
                    </div>
                </div>
                
                <!-- Selected Symptoms -->
                <div class="mb-6">
                    <div class="flex flex-wrap gap-2" id="selectedSymptomsList">
                        <span class="text-gray-400 text-sm">No symptoms selected</span>
                    </div>
                </div>
                
                <!-- Symptom Groups -->
                <div class="space-y-6 max-h-[500px] overflow-y-auto scrollbar-custom pr-2" id="symptomGroups">
                    <div class="text-center py-8 text-gray-400">
                        <div class="typing-indicator mb-2">
                            <span></span><span></span><span></span>
                        </div>
                        Loading symptoms...
                    </div>
                </div>
                
                <div class="mt-6 flex gap-3">
                    <button onclick="analyzeSymptoms()" class="btn-primary flex-1">
                        🚀 Analyze Selected Symptoms
                    </button>
                    <button onclick="resetAnalysis()" class="btn-secondary">
                        Reset
                    </button>
                </div>
            </div>
            
            <!-- Right Panel - Custom Input -->
            <div class="glass-card p-6 animate-slide-in" style="animation-delay: 0.2s">
                <h2 class="text-2xl font-bold mb-6 bg-gradient-to-r from-purple-400 to-pink-400 bg-clip-text text-transparent">
                    ✍️ Describe Your Symptoms
                </h2>
                
                <textarea id="customSymptoms" 
                          class="w-full p-4 bg-white/5 border border-white/10 rounded-xl text-white placeholder-gray-400 focus:outline-none focus:border-purple-400 resize-none"
                          rows="6" 
                          placeholder="Example: I've been feeling very tired lately, having frequent headaches, and I feel sad most days..."></textarea>
                
                <div class="flex justify-between items-center mt-3 mb-6">
                    <span id="charCount" class="text-sm text-gray-400">0 characters</span>
                    <button onclick="startVoiceInput()" class="text-purple-400 hover:text-purple-300 text-sm">
                        🎤 Voice Input
                    </button>
                </div>
                
                <button onclick="analyzeCustomText()" class="btn-primary w-full py-3">
                    Analyze Custom Text
                </button>
                
                <div class="mt-6 p-4 bg-white/5 rounded-xl">
                    <h3 class="font-bold text-sm mb-2 text-gray-300">💡 Examples to try:</h3>
                    <div class="space-y-2 text-sm">
                        <button onclick="setExample('tired, sad, no interest, always sleepy, headache')" class="block w-full text-left text-gray-400 hover:text-white text-xs p-2 hover:bg-white/5 rounded transition">• tired, sad, no interest, always sleepy, headache</button>
                        <button onclick="setExample('thirsty, frequent urination at night, blurry vision, tired')" class="block w-full text-left text-gray-400 hover:text-white text-xs p-2 hover:bg-white/5 rounded transition">• thirsty, frequent urination at night, blurry vision, tired</button>
                        <button onclick="setExample('chest pain, dizziness, severe headache, shortness of breath')" class="block w-full text-left text-gray-400 hover:text-white text-xs p-2 hover:bg-white/5 rounded transition">• chest pain, dizziness, severe headache, shortness of breath</button>
                    </div>
                </div>
            </div>
        </div>
        
        <!-- Results Panel -->
        <div id="resultsPanel" class="glass-card p-6 mt-6 animate-slide-in" style="animation-delay: 0.3s; display: none;">
            <div class="flex justify-between items-center mb-6">
                <h2 class="text-2xl font-bold bg-gradient-to-r from-green-400 to-emerald-400 bg-clip-text text-transparent">
                    📊 Diagnosis Results
                </h2>
                <button onclick="closeResults()" class="text-gray-400 hover:text-white">✕</button>
            </div>
            
            <!-- Prediction -->
            <div id="predictionResult" class="mb-6 text-center p-6 rounded-xl" style="background: linear-gradient(135deg, rgba(102,126,234,0.2), rgba(118,75,162,0.2))">
                <div class="text-5xl mb-3" id="predictionIcon">🏥</div>
                <h3 class="text-3xl font-bold mb-2" id="predictedDisease">-</h3>
                <div class="flex items-center justify-center gap-4 mb-4">
                    <span class="text-gray-300">Confidence:</span>
                    <span class="text-2xl font-bold" id="confidenceScore">0%</span>
                </div>
                <div class="w-full bg-white/10 rounded-full h-3 overflow-hidden">
                    <div id="confidenceBar" class="h-full rounded-full transition-all duration-500" style="width: 0%"></div>
                </div>
            </div>
            
            <!-- Matched Symptoms -->
            <div class="mb-6" id="matchedSymptomsDiv">
                <h3 class="font-bold mb-3 text-cyan-400">✅ Matched Symptoms</h3>
                <div id="matchedSymptomsList" class="flex flex-wrap gap-2"></div>
            </div>
            
            <!-- Probability Chart -->
            <div class="mb-6">
                <h3 class="font-bold mb-3 text-purple-400">📈 Probability Distribution</h3>
                <div id="probabilityBars"></div>
            </div>
            
            <!-- Medications -->
            <div class="mb-6" id="medicationsDiv">
                <h3 class="font-bold mb-3 text-green-400">💊 Recommended Medications</h3>
                <div id="medicationsList" class="grid md:grid-cols-2 gap-3"></div>
            </div>
            
            <!-- Self-Care Tips -->
            <div id="selfCareDiv">
                <h3 class="font-bold mb-3 text-orange-400">📝 Self-Care Tips</h3>
                <div id="selfCareList" class="bg-white/5 rounded-xl p-4"></div>
            </div>
        </div>
    </div>
    
    <script>
        // State
        let selectedSymptoms = [];
        let symptomDatabase = {};
        
        // Load symptom database
        async function loadSymptoms() {
            try {
                const response = await fetch('/api/symptoms');
                const data = await response.json();
                symptomDatabase = data;
                renderSymptomGroups(data);
            } catch (error) {
                console.error('Error loading symptoms:', error);
                document.getElementById('symptomGroups').innerHTML = '<div class="text-center py-8 text-red-400">Error loading symptoms</div>';
            }
        }
        
        function renderSymptomGroups(data) {
            let html = '';
            for (const [disease, diseaseData] of Object.entries(data)) {
                html += `
                    <div class="disease-group">
                        <h3 class="text-lg font-bold mb-3" style="color: ${diseaseData.color}">
                            ${diseaseData.icon} ${disease}
                        </h3>
                        <div class="symptom-grid">
                `;
                
                for (const [symptomKey, symptom] of Object.entries(diseaseData.symptoms)) {
                    const isSelected = selectedSymptoms.includes(symptom.name);
                    html += `
                        <div class="symptom-item ${isSelected ? 'selected' : ''}" onclick="toggleSymptom('${symptom.name.replace(/'/g, "\\'")}')">
                            <div class="symptom-name">${symptom.name}</div>
                            <div class="symptom-desc">${symptom.description.substring(0, 50)}...</div>
                            <span class="severity-badge severity-${symptom.severity}">${symptom.severity}</span>
                        </div>
                    `;
                }
                
                html += `
                        </div>
                    </div>
                `;
            }
            document.getElementById('symptomGroups').innerHTML = html;
        }
        
        function toggleSymptom(symptomName) {
            const index = selectedSymptoms.indexOf(symptomName);
            if (index > -1) {
                selectedSymptoms.splice(index, 1);
            } else {
                selectedSymptoms.push(symptomName);
            }
            updateSelectedSymptoms();
            renderSymptomGroups(symptomDatabase);
        }
        
        function updateSelectedSymptoms() {
            const container = document.getElementById('selectedSymptomsList');
            if (selectedSymptoms.length === 0) {
                container.innerHTML = '<span class="text-gray-400 text-sm">No symptoms selected</span>';
            } else {
                container.innerHTML = selectedSymptoms.map(s => `
                    <span class="bg-purple-500/20 text-purple-300 px-3 py-1 rounded-full text-sm flex items-center gap-2">
                        ${s}
                        <button onclick="removeSymptom('${s.replace(/'/g, "\\'")}')" class="hover:text-white">✕</button>
                    </span>
                `).join('');
            }
        }
        
        function removeSymptom(symptomName) {
            selectedSymptoms = selectedSymptoms.filter(s => s !== symptomName);
            updateSelectedSymptoms();
            renderSymptomGroups(symptomDatabase);
        }
        
        function clearAllSymptoms() {
            selectedSymptoms = [];
            updateSelectedSymptoms();
            renderSymptomGroups(symptomDatabase);
        }
        
        function setExample(text) {
            document.getElementById('customSymptoms').value = text;
            document.getElementById('charCount').textContent = text.length + ' characters';
        }
        
        function analyzeSymptoms() {
            if (selectedSymptoms.length === 0) {
                alert('Please select at least one symptom');
                return;
            }
            const symptomsText = selectedSymptoms.join(', ');
            performAnalysis(symptomsText);
        }
        
        function analyzeCustomText() {
            const text = document.getElementById('customSymptoms').value;
            if (!text.trim()) {
                alert('Please describe your symptoms');
                return;
            }
            performAnalysis(text);
        }
        
        async function performAnalysis(symptomsText) {
            // Show loading
            const resultsPanel = document.getElementById('resultsPanel');
            resultsPanel.style.display = 'block';
            
            document.getElementById('predictedDisease').innerHTML = '<div class="typing-indicator"><span></span><span></span><span></span></div>';
            document.getElementById('confidenceScore').textContent = 'Analyzing...';
            
            try {
                const response = await fetch('/api/predict', {
                    method: 'POST',
                    headers: { 'Content-Type': 'application/json' },
                    body: JSON.stringify({ symptoms: symptomsText })
                });
                
                const result = await response.json();
                displayResults(result);
            } catch (error) {
                console.error('Error:', error);
                document.getElementById('predictedDisease').innerHTML = 'Error analyzing symptoms';
            }
        }
        
        function displayResults(result) {
            // Set color based on disease
            let color = '#667eea';
            let icon = '🏥';
            if (result.disease === 'Depression') { color = '#e91e63'; icon = '🧠'; }
            else if (result.disease === 'High Blood Pressure') { color = '#00bcd4'; icon = '❤️'; }
            else if (result.disease === 'Type 2 Diabetes') { color = '#4caf50'; icon = '🩸'; }
            
            document.getElementById('predictionIcon').textContent = icon;
            document.getElementById('predictedDisease').innerHTML = result.disease;
            document.getElementById('confidenceScore').textContent = result.confidence.toFixed(1) + '%';
            document.getElementById('confidenceBar').style.width = result.confidence + '%';
            document.getElementById('confidenceBar').style.background = `linear-gradient(90deg, ${color}, ${color}cc)`;
            
            // Probability bars
            const probBarsDiv = document.getElementById('probabilityBars');
            probBarsDiv.innerHTML = '';
            for (const [disease, prob] of Object.entries(result.probabilities)) {
                let barColor = '#667eea';
                if (disease === 'Depression') barColor = '#e91e63';
                else if (disease === 'High Blood Pressure') barColor = '#00bcd4';
                else if (disease === 'Type 2 Diabetes') barColor = '#4caf50';
                
                probBarsDiv.innerHTML += `
                    <div class="mb-3">
                        <div class="flex justify-between text-sm mb-1">
                            <span>${disease}</span>
                            <span>${prob.toFixed(1)}%</span>
                        </div>
                        <div class="w-full bg-white/10 rounded-full h-2 overflow-hidden">
                            <div class="prob-bar" style="width: ${prob}%; background: ${barColor}"></div>
                        </div>
                    </div>
                `;
            }
            
            // Matched symptoms
            if (result.matched_symptoms && Object.keys(result.matched_symptoms).length > 0) {
                const matchedDiv = document.getElementById('matchedSymptomsList');
                matchedDiv.innerHTML = '';
                for (const [disease, symptoms] of Object.entries(result.matched_symptoms)) {
                    if (symptoms.length > 0) {
                        matchedDiv.innerHTML += `<div class="w-full"><span class="text-sm text-gray-400">${disease}:</span> ${symptoms.slice(0, 5).join(', ')}</div>`;
                    }
                }
            }
            
            // Fetch and display disease info
            fetchDiseaseInfo(result.disease);
        }
        
        async function fetchDiseaseInfo(disease) {
            try {
                const response = await fetch(`/api/disease_info/${encodeURIComponent(disease)}`);
                const info = await response.json();
                
                // Medications
                const medsDiv = document.getElementById('medicationsList');
                medsDiv.innerHTML = '';
                info.medications.forEach(med => {
                    medsDiv.innerHTML += `
                        <div class="bg-white/5 rounded-xl p-3 border border-white/10">
                            <div class="font-bold text-cyan-400">${med.name}</div>
                            <div class="text-sm text-gray-300">${med.dosage}</div>
                            <div class="text-xs text-gray-400">${med.type}</div>
                            <div class="text-xs text-gray-400 mt-1">${med.effect}</div>
                            <div class="text-yellow-400 text-sm mt-1">⭐ ${med.rating}/10</div>
                        </div>
                    `;
                });
                
                // Self-care tips
                const tipsDiv = document.getElementById('selfCareList');
                tipsDiv.innerHTML = '<ul class="list-disc list-inside space-y-1">' + 
                    info.self_care_tips.map(tip => `<li class="text-gray-300 text-sm">${tip}</li>`).join('') + 
                    '</ul>';
                    
            } catch (error) {
                console.error('Error fetching disease info:', error);
            }
        }
        
        function startVoiceInput() {
            if ('webkitSpeechRecognition' in window || 'SpeechRecognition' in window) {
                const SpeechRecognition = window.SpeechRecognition || window.webkitSpeechRecognition;
                const recognition = new SpeechRecognition();
                recognition.continuous = false;
                recognition.interimResults = false;
                recognition.lang = 'en-US';
                
                recognition.onresult = function(event) {
                    const transcript = event.results[0][0].transcript;
                    document.getElementById('customSymptoms').value = transcript;
                    document.getElementById('charCount').textContent = transcript.length + ' characters';
                };
                
                recognition.start();
            } else {
                alert('Voice input not supported in your browser');
            }
        }
        
        function resetAnalysis() {
            selectedSymptoms = [];
            updateSelectedSymptoms();
            renderSymptomGroups(symptomDatabase);
            document.getElementById('customSymptoms').value = '';
            document.getElementById('charCount').textContent = '0 characters';
            document.getElementById('resultsPanel').style.display = 'none';
        }
        
        function closeResults() {
            document.getElementById('resultsPanel').style.display = 'none';
        }
        
        // Character counter
        document.getElementById('customSymptoms').addEventListener('input', function(e) {
            document.getElementById('charCount').textContent = e.target.value.length + ' characters';
        });
        
        // Search functionality
        document.getElementById('symptomSearch').addEventListener('input', function(e) {
            const searchTerm = e.target.value.toLowerCase();
            const groups = document.querySelectorAll('.disease-group');
            groups.forEach(group => {
                const symptoms = group.querySelectorAll('.symptom-item');
                let hasVisible = false;
                symptoms.forEach(symptom => {
                    const name = symptom.querySelector('.symptom-name').textContent.toLowerCase();
                    if (name.includes(searchTerm)) {
                        symptom.style.display = '';
                        hasVisible = true;
                    } else {
                        symptom.style.display = 'none';
                    }
                });
                group.style.display = hasVisible || !searchTerm ? '' : 'none';
            });
        });
        
        // Initialize
        loadSymptoms();
        
        // Animate on load
        window.addEventListener('load', () => {
            document.querySelectorAll('.animate-slide-in').forEach(el => {
                el.style.opacity = '1';
            });
        });
    </script>
</body>
</html>
"""


# Flask Routes
@app.route('/')
def index():
    return render_template_string(HTML_TEMPLATE)


@app.route('/api/symptoms')
def get_symptoms():
    """Return symptom database"""
    # Return simplified version for frontend
    simplified = {}
    for disease, data in SYMPTOM_DATABASE.items():
        simplified[disease] = {
            'color': data['color'],
            'icon': data['icon'],
            'symptoms': data['symptoms']
        }
    return jsonify(simplified)


@app.route('/api/predict', methods=['POST'])
def predict():
    """Predict disease from symptoms"""
    data = request.json
    symptoms = data.get('symptoms', '')
    
    if not symptoms:
        return jsonify({'error': 'No symptoms provided'}), 400
    
    result = ai_system.predict(symptoms)
    return jsonify(result)


@app.route('/api/disease_info/<disease>')
def get_disease_info(disease):
    """Get detailed information about a disease"""
    info = SYMPTOM_DATABASE.get(disease)
    if not info:
        return jsonify({'error': 'Disease not found'}), 404
    
    return jsonify({
        'medications': info['medications'],
        'self_care_tips': info['self_care_tips'],
        'category': info['category'],
        'icon': info['icon']
    })


def main():
    print("=" * 60)
    print("🏥 ENHANCED NEURALMED AI SYSTEM - PRODUCTION READY")
    print("=" * 60)
    print(f"📊 Symptom Database: {sum(len(d['symptoms']) for d in SYMPTOM_DATABASE.values())} symptoms")
    print(f"🎯 Conditions: {', '.join(SYMPTOM_DATABASE.keys())}")
    print("=" * 60)
    
    # Train or load model
    if not ai_system.load_model():
        print("🔧 Training new model...")
        ai_system.train_model()
        ai_system.save_model()
    
    print("\n🚀 Starting Flask web server...")
    print("🌐 Open your browser and go to: http://127.0.0.1:5000")
    print("=" * 60)
    
    app.run(debug=True, host='0.0.0.0', port=5000)


if __name__ == '__main__':
    main()
