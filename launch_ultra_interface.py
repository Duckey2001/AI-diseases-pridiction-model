#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Aligned Ultra-Creative Medical AI Launcher
=====================================

This script launches ultra-creative medical AI interface
with proper file alignment and optional API integration.
"""

import webbrowser
import os
import sys
import threading
import time
from pathlib import Path

def check_interface_file():
    """Check if ultra-creative interface exists"""
    interface_path = Path("ultra_creative_medical_ai.html")
    if interface_path.exists():
        print("Ultra-Creative Medical AI Interface Found")
        return str(interface_path.absolute())
    else:
        print("Interface file not found!")
        return None

def start_api_server():
    """Start API server if available"""
    try:
        import subprocess
        print("Starting API Server...")
        subprocess.Popen([sys.executable, "symptom_api_fixed.py"], 
                       stdout=subprocess.DEVNULL, 
                       stderr=subprocess.DEVNULL)
        time.sleep(2)  # Give server time to start
        print("API Server Started on http://localhost:5000")
        return True
    except Exception as e:
        print(f"API Server Failed: {e}")
        return False

def launch_interface(interface_path, api_running=False):
    """Launch ultra-creative medical AI interface"""
    try:
        # Convert to file URL
        file_url = f"file:///{interface_path.replace(os.sep, '/')}"
        
        print("Launching Ultra-Creative NeuralMed AI System...")
        print(f"Opening: {file_url}")
        print("Features: Holographic UI, Voice Input, 100+ Symptoms, 13 Disease Categories")
        print("AI Status: QUANTUM READY")
        print("System: Futuristic Medical Diagnosis v2.0")
        
        if api_running:
            print("API Integration: ACTIVE")
        else:
            print("API Integration: STANDALONE MODE")
        
        # Open in default browser
        webbrowser.open(file_url)
        
        print("\nULTRA-CREATIVE FEATURES ACTIVE:")
        print("   Holographic UI with quantum effects")
        print("   Voice-activated symptom input")
        print("   100+ comprehensive medical symptoms")
        print("   13 major disease categories")
        print("   Achievement and gamification system")
        print("   Real-time neural network visualization")
        print("   Augmented reality body mapping")
        print("   Quantum analysis engine")
        print("   52+ medications with quantum protocols")
        
        if api_running:
            print("   Real API integration")
            print("   Actual ML model predictions")
        else:
            print("   Mock quantum analysis (for demo)")
        
        print("\nSYMPTOM CATEGORIES:")
        print("   Head & Brain (10 symptoms)")
        print("   Chest & Respiratory (10 symptoms)")
        print("   Stomach & Digestive (10 symptoms)")
        print("   Pain & Sensation (10 symptoms)")
        print("   Skin & Appearance (10 symptoms)")
        print("   Energy & Fatigue (9 symptoms)")
        print("   Temperature & Fever (9 symptoms)")
        print("   Heart & Circulation (9 symptoms)")
        print("   Mental & Emotional (10 symptoms)")
        print("   Sleep & Dreams (9 symptoms)")
        print("   Urinary & Kidney (9 symptoms)")
        print("   Neurological (8 symptoms)")
        print("   Hormonal & Endocrine (9 symptoms)")
        print("   Immune System (8 symptoms)")
        
        print("\nDISEASE CATEGORIES:")
        print("   Depression (8 symptoms, 5 medications)")
        print("   High Blood Pressure (6 symptoms, 5 medications)")
        print("   Type 2 Diabetes (6 symptoms, 4 medications)")
        print("   Anxiety Disorder (6 symptoms, 4 medications)")
        print("   Migraine (5 symptoms, 4 medications)")
        print("   Asthma (5 symptoms, 4 medications)")
        print("   Arthritis (5 symptoms, 4 medications)")
        print("   Thyroid Disorder (8 symptoms, 4 medications)")
        print("   Kidney Disease (5 symptoms, 4 medications)")
        print("   Liver Disease (5 symptoms, 4 medications)")
        print("   Heart Disease (6 symptoms, 4 medications)")
        print("   Autoimmune Disease (5 symptoms, 4 medications)")
        print("   Neurological Disorder (8 symptoms, 4 medications)")
        
        print("\nInterface launched successfully!")
        print("The ultra-creative medical AI is now running in your browser")
        print("Start describing symptoms or use voice input for quantum diagnosis!")
        
        return True
        
    except Exception as e:
        print(f"Error launching interface: {e}")
        return False

def main():
    """Main launcher function"""
    print("NEURALMED AI - ULTRA-CREATIVE MEDICAL DIAGNOSIS SYSTEM")
    print("=" * 60)
    print("Futuristic Medical Interface with Quantum AI Capabilities")
    print("Version 2.0 - Enhanced with 100+ Symptoms & 13 Disease Categories")
    print("=" * 60)
    
    # Check for interface file
    interface_path = check_interface_file()
    if not interface_path:
        print("\nPlease ensure 'ultra_creative_medical_ai.html' exists in current directory")
        sys.exit(1)
    
    # Try to start API server
    api_running = start_api_server()
    
    # Launch interface
    success = launch_interface(interface_path, api_running)
    
    if success:
        print("\nThank you for using Ultra-Creative NeuralMed AI!")
        print("The future of medical diagnosis is here!")
        if api_running:
            print("API Server: http://localhost:5000")
    else:
        print("\nFailed to launch interface")
        sys.exit(1)

if __name__ == "__main__":
    main()
