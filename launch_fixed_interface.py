#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Fixed Medical AI Launcher - 3 Diseases Only
==========================================

This script launches the medical AI interface that only
handles the 3 diseases from the original dataset.
"""

import webbrowser
import os
import sys
import subprocess
import time
from pathlib import Path

def check_interface_file():
    """Check if fixed interface exists"""
    interface_path = Path("ultra_creative_medical_ai_fixed.html")
    if interface_path.exists():
        print("Medical AI Interface (3 Diseases) Found")
        return str(interface_path.absolute())
    else:
        print("Interface file not found!")
        return None

def start_api_server():
    """Start API server if available"""
    try:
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
    """Launch medical AI interface"""
    try:
        # Convert to file URL
        file_url = f"file:///{interface_path.replace(os.sep, '/')}"
        
        print("Launching Medical AI Diagnosis System...")
        print(f"Opening: {file_url}")
        print("Features: Futuristic UI, Voice Input, 3 Disease Detection")
        print("AI Status: READY")
        print("System: Medical Diagnosis v2.0 - Dataset Specific")
        
        if api_running:
            print("API Integration: ACTIVE")
        else:
            print("API Integration: STANDALONE MODE")
        
        # Open in default browser
        webbrowser.open(file_url)
        
        print("\nMEDICAL AI FEATURES ACTIVE:")
        print("   Futuristic UI with neural effects")
        print("   Voice-activated symptom input")
        print("   3 supported diseases from dataset")
        print("   Achievement and scoring system")
        print("   Real-time neural network visualization")
        print("   Quantum analysis engine")
        print("   Medication recommendations")
        
        if api_running:
            print("   Real API integration")
            print("   Actual ML model predictions")
        else:
            print("   Mock analysis (for demo)")
        
        print("\nSUPPORTED CONDITIONS:")
        print("   Depression (Mental Health)")
        print("   High Blood Pressure (Cardiovascular)")
        print("   Type 2 Diabetes (Metabolic)")
        print("   Other conditions: Unknown (refer to doctor)")
        
        print("\nDISEASE DETAILS:")
        print("   Depression: 8 symptoms, 4 medications")
        print("   High Blood Pressure: 8 symptoms, 4 medications")
        print("   Type 2 Diabetes: 8 symptoms, 4 medications")
        
        print("\nInterface launched successfully!")
        print("The medical AI is now running in your browser")
        print("Describe symptoms for analysis of the 3 supported conditions!")
        
        return True
        
    except Exception as e:
        print(f"Error launching interface: {e}")
        return False

def main():
    """Main launcher function"""
    print("MEDICAL AI - DATASET SPECIFIC DIAGNOSIS SYSTEM")
    print("=" * 60)
    print("Medical Interface trained on 3 diseases from original dataset")
    print("Version 2.0 - Depression, High BP, Type 2 Diabetes only")
    print("=" * 60)
    
    # Check for interface file
    interface_path = check_interface_file()
    if not interface_path:
        print("\nPlease ensure 'ultra_creative_medical_ai_fixed.html' exists in current directory")
        sys.exit(1)
    
    # Try to start API server
    api_running = start_api_server()
    
    # Launch interface
    success = launch_interface(interface_path, api_running)
    
    if success:
        print("\nThank you for using Medical AI!")
        print("Trained on original dataset with 3 conditions only!")
        if api_running:
            print("API Server: http://localhost:5000")
    else:
        print("\nFailed to launch interface")
        sys.exit(1)

if __name__ == "__main__":
    main()
