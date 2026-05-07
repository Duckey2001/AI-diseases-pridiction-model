#!/usr/bin/env python3
"""
╔══════════════════════════════════════════════════════════════════╗
║         💊 PHARMA-MIND: Smart Drug Review Classifier           ║
║              Where AI Meets Medical Wisdom                     ║
╚══════════════════════════════════════════════════════════════════╝

A cognitive pharmaceutical guardian that transforms drug reviews
into actionable medical insights through machine learning alchemy.

🧬 What emerges from this script:
   ├── Neural Network Alchemist (ML Training)
   ├── Digital Pharmacist (Flask API)
   └── Medical Oracle Interface (Web Dashboard)

🔮 To summon this pharmaceutical spirit:
    python pharma_mind.py [--enlighten] [--portal 5000]

✨ Options:
    --enlighten   Re-forge the neural pathways from scratch
    --portal      The gateway port for wisdom access (default: 5000)
    --diagnose    Check the health of dependencies and exit
"""

import os
import sys
import argparse
import subprocess
import webbrowser
import time
import signal
from pathlib import Path
from typing import Dict, List, Optional
from dataclasses import dataclass
from rich.console import Console
from rich.table import Table
from rich.progress import Progress, SpinnerColumn, TextColumn
from rich.panel import Panel
from rich.style import Style
from rich.text import Text
from rich.live import Live
from rich.layout import Layout

# Initialize the storyteller
console = Console()

# 🎨 Color Palette of Medical Wisdom
COLORS = {
    'pharma': 'bold cyan',
    'success': 'bold green',
    'warning': 'bold yellow',
    'error': 'bold red',
    'magic': 'bold magenta',
    'info': 'bold blue',
    'neural': 'purple',
}

# 🧪 Pharmaceutical Emoji Dictionary
EMOJIS = {
    'pill': '💊',
    'brain': '🧠',
    'gear': '⚙️',
    'chart': '📊',
    'rocket': '🚀',
    'check': '✅',
    'cross': '❌',
    'magic': '✨',
    'flask': '🧪',
    'crystal': '🔮',
    'star': '⭐',
    'shield': '🛡️',
    'heart': '❤️',
    'lightning': '⚡',
    'books': '📚',
    'beaker': '🧫',
    'dna': '🧬',
    'satellite': '🛰️',
    'pharmacy': '🏪',
}

@dataclass
class SystemDiagnostic:
    """Health check results for our pharmaceutical AI"""
    deps_healthy: bool
    data_present: bool
    model_trained: bool
    wisdom_ready: bool
    
    def all_systems_go(self) -> bool:
        return all([self.deps_healthy, self.data_present])


class PharmaMindLauncher:
    """The grand conductor of our pharmaceutical symphony"""
    
    def __init__(self):
        self.console = Console()
        self.required_potions = {
            'flask': '🏺 Flask - The API Alchemist',
            'flask-cors': '🌐 CORS - Cross-Realm Gateway',
            'pandas': '🐼 Pandas - Data Manipulation Druid',
            'numpy': '🔢 NumPy - Numerical Enchanter',
            'scikit-learn': '🤖 Scikit-Learn - Learning Shaman',
            'nltk': '📝 NLTK - Language Whisperer',
            'matplotlib': '📈 Matplotlib - Vision Conjurer',
            'seaborn': '🎨 Seaborn - Statistical Artist',
            'xgboost': '🌲 XGBoost - Gradient Forest Sage',
            'streamlit': '💫 Streamlit - Interface Mage',
        }
        self.system_diagnostic = None
        
    def display_grand_title(self):
        """Paint the masterpiece title"""
        title_text = """
    ╔══════════════════════════════════════════════════════════════╗
    ║         💊 PHARMA-MIND: Cognitive Drug Classifier          ║
    ║              Where AI Meets Medical Wisdom                 ║
    ╚══════════════════════════════════════════════════════════════╝
        """
        
        subtitle = Text(
            "\n🧬 Transforming patient voices into pharmaceutical intelligence 🧬\n",
            style=COLORS['magic']
        )
        
        self.console.print(Panel.fit(
            title_text, 
            border_style=COLORS['pharma'],
            title="🌟 PHARMA-MIND 🌟",
            subtitle="v1.0 - Neural Prescription Engine"
        ))
        self.console.print(subtitle)
    
    def run_mystical_diagnostic(self) -> SystemDiagnostic:
        """Perform a mystical health check on the system"""
        
        with Progress(
            SpinnerColumn(),
            TextColumn("[progress.description]{task.description}"),
            console=self.console,
        ) as progress:
            
            # Check dependencies with magical incantations
            task1 = progress.add_task(
                f"{EMOJIS['crystal']} Scanning pharmaceutical libraries...", 
                total=None
            )
            deps_healthy = self._check_magical_dependencies(progress)
            progress.remove_task(task1)
            
            # Check data scrolls
            task2 = progress.add_task(
                f"{EMOJIS['books']} Examining ancient data scrolls...", 
                total=None
            )
            data_present = self._check_data_scrolls()
            progress.remove_task(task2)
            
            # Check neural pathways
            task3 = progress.add_task(
                f"{EMOJIS['brain']} Probing neural pathways...", 
                total=None
            )
            model_trained = self._check_neural_pathways()
            progress.remove_task(task3)
            
            return SystemDiagnostic(
                deps_healthy=deps_healthy,
                data_present=data_present,
                model_trained=model_trained,
                wisdom_ready=(deps_healthy and data_present)
            )
    
    def _check_magical_dependencies(self, progress) -> bool:
        """Verify all magical potions are properly brewed"""
        missing_potions = []
        corrupted_potions = []
        
        for potion_name, potion_desc in self.required_potions.items():
            try:
                __import__(potion_name.replace('-', '_'))
                self.console.print(f"  {EMOJIS['check']} {potion_desc}", style=COLORS['success'])
            except ImportError:
                self.console.print(f"  {EMOJIS['cross']} {potion_desc}", style=COLORS['error'])
                missing_potions.append(potion_name)
        
        if missing_potions:
            self.console.print("\n🔮 Missing Potions Detected!", style=COLORS['warning'])
            self.console.print("\nBrew them with this incantation:")
            brew_command = f"pip install {' '.join(missing_potions)}"
            
            brew_panel = Panel(
                brew_command,
                title="🧪 Potion Recipe",
                border_style=COLORS['magic'],
                subtitle="Run this in your terminal of power"
            )
            self.console.print(brew_panel)
            return False
        
        return True
    
    def _check_data_scrolls(self) -> bool:
        """Verify the ancient data scrolls exist"""
        sacred_scrolls = {
            'balancedTrain_data.csv': 'Training Wisdom Scroll',
            'balancedTest_data.csv': 'Testing Wisdom Scroll',
        }
        
        all_scrolls_present = True
        
        for scroll, description in sacred_scrolls.items():
            if os.path.exists(scroll):
                size = os.path.getsize(scroll)
                self.console.print(
                    f"  {EMOJIS['check']} {description} [{self._format_size(size)}]",
                    style=COLORS['success']
                )
            else:
                self.console.print(
                    f"  {EMOJIS['cross']} {description} [MISSING]",
                    style=COLORS['error']
                )
                all_scrolls_present = False
        
        if not all_scrolls_present:
            self.console.print(
                "\n📜 Missing sacred scrolls! Place them in the current directory.",
                style=COLORS['warning']
            )
        
        return all_scrolls_present
    
    def _check_neural_pathways(self) -> bool:
        """Check if the trained mind exists"""
        if os.path.exists('drug_classifier_model.pkl'):
            size = os.path.getsize('drug_classifier_model.pkl')
            self.console.print(
                f"  {EMOJIS['brain']} Neural Network Found [{self._format_size(size)}]",
                style=COLORS['success']
            )
            return True
        else:
            self.console.print(
                f"  {EMOJIS['cross']} No Neural Network Found",
                style=COLORS['warning']
            )
            return False
    
    def _format_size(self, size: int) -> str:
        """Transform bytes into human-readable wisdom"""
        for unit in ['B', 'KB', 'MB', 'GB']:
            if size < 1024.0:
                return f"{size:.1f} {unit}"
            size /= 1024.0
        return f"{size:.1f} TB"
    
    def enlighten_neural_network(self):
        """Train the neural network with pharmaceutical wisdom"""
        
        console.rule("[bold cyan]🧠 NEURAL ENLIGHTENMENT PROTOCOL 🧠")
        
        stages = [
            f"{EMOJIS['beaker']} Gathering Pharmaceutical Knowledge",
            f"{EMOJIS['dna']} Extracting Molecular Features",
            f"{EMOJIS['gear']} Calibrating Neural Pathways",
            f"{EMOJIS['flask']} Distilling Medical Wisdom",
            f"{EMOJIS['crystal']} Awakening the Oracle",
        ]
        
        try:
            from drug_review_classifier import DrugReviewClassifier
            
            with Progress(
                SpinnerColumn(),
                TextColumn("[progress.description]{task.description}"),
                console=self.console,
            ) as progress:
                
                tasks = []
                for stage in stages:
                    tasks.append(progress.add_task(stage, total=None))
                
                # Stage 1: Load Data
                classifier = DrugReviewClassifier()
                if not classifier.load_data():
                    self.console.print("Failed to load the ancient scrolls!", style=COLORS['error'])
                    return False
                progress.remove_task(tasks[0])
                
                # Stage 2: Clean & Engineer
                classifier.task1_data_cleaning()
                progress.remove_task(tasks[1])
                
                # Stage 3: Feature Engineering
                X_train, X_test, y_train, y_test, numerical_features = classifier.task2_feature_engineering()
                if X_train is None:
                    self.console.print("Feature alchemy failed!", style=COLORS['error'])
                    return False
                progress.remove_task(tasks[2])
                
                # Stage 4: Model Selection
                best_model_name, best_model = classifier.task3_model_determination(X_train, y_train)
                progress.remove_task(tasks[3])
                
                # Stage 5: Training & Tuning
                trained_model, test_accuracy = classifier.task4_model_training(
                    X_train, X_test, y_train, y_test, best_model_name, best_model
                )
                tuned_model = classifier.task5_model_tuning(X_train, y_train, best_model_name, trained_model)
                progress.remove_task(tasks[4])
            
            # Success Celebration
            results_table = Table(title="✨ Neural Enlightenment Complete!", style=COLORS['success'])
            results_table.add_column("Achievement", style=COLORS['pharma'])
            results_table.add_column("Value", style=COLORS['success'])
            
            results_table.add_row(
                f"{EMOJIS['brain']} Best Model", 
                best_model_name
            )
            results_table.add_row(
                f"{EMOJIS['star']} Accuracy", 
                f"{test_accuracy:.2%}"
            )
            results_table.add_row(
                f"{EMOJIS['shield']} Status", 
                "ENLIGHTENED"
            )
            
            self.console.print(results_table)
            
            # Create dashboard and report
            classifier.task6_prediction_dashboard()
            classifier.generate_report()
            
            self.console.print(
                f"\n{EMOJIS['rocket']} Pharmaceutical Oracle is ready!",
                style=COLORS['success']
            )
            
            return True
            
        except Exception as e:
            self.console.print(
                f"\n{EMOJIS['cross']} Enlightenment failed: {str(e)}",
                style=COLORS['error']
            )
            return False
    
    def activate_pharma_portal(self, port: int = 5000):
        """Open the gateway to pharmaceutical wisdom"""
        
        console.rule(f"[bold cyan]{EMOJIS['pharmacy']} ACTIVATING PHARMA PORTAL :{port} {EMOJIS['pharmacy']}")
        
        try:
            import smart_drug_api
            
            # Create a beautiful startup message
            startup = Table.grid(padding=1)
            startup.add_column(style="bold cyan", justify="right")
            startup.add_column(style="bold green")
            
            startup.add_row(
                f"{EMOJIS['satellite']} Portal Address:", 
                f"http://localhost:{port}"
            )
            startup.add_row(
                f"{EMOJIS['heart']} Health Endpoint:", 
                f"http://localhost:{port}/health"
            )
            startup.add_row(
                f"{EMOJIS['brain']} Prediction API:", 
                f"http://localhost:{port}/api/predict"
            )
            
            panel = Panel(
                startup,
                title=f"🌟 Pharma-Mind Portal Active 🌟",
                border_style=COLORS['pharma'],
                subtitle="Press Ctrl+C to close the portal"
            )
            
            self.console.print(panel)
            
            # Open the browser automatically
            def open_wisdom_gate():
                time.sleep(2)
                webbrowser.open(f'http://localhost:{port}')
                self.console.print(
                    f"\n{EMOJIS['magic']} Browser portal opened automatically!",
                    style=COLORS['magic']
                )
            
            import threading
            browser_thread = threading.Thread(target=open_wisdom_gate)
            browser_thread.daemon = True
            browser_thread.start()
            
            # Handle graceful shutdown
            def signal_handler(sig, frame):
                self.console.print(
                    f"\n\n{EMOJIS['shield']} Closing Pharma Portal gracefully...",
                    style=COLORS['warning']
                )
                sys.exit(0)
            
            signal.signal(signal.SIGINT, signal_handler)
            
            # Start the Flask server
            smart_drug_api.app.run(
                debug=False, 
                host='0.0.0.0', 
                port=port,
                use_reloader=False
            )
            
        except Exception as e:
            self.console.print(
                f"\n{EMOJIS['cross']} Portal activation failed: {str(e)}",
                style=COLORS['error']
            )
            self.console.print(
                "\nTip: Ensure the 'smart_drug_api.py' scroll exists!",
                style=COLORS['warning']
            )
            return False
    
    def perform_ritual(self, force_train: bool = False, port: int = 5000, diagnose_only: bool = False):
        """The grand ritual to awaken the pharmaceutical oracle"""
        
        self.display_grand_title()
        
        # Phase 1: Diagnostic Scan
        console.rule(f"[bold blue]{EMOJIS['magic']} PHASE 1: MYSTICAL DIAGNOSTIC SCAN {EMOJIS['magic']}")
        self.system_diagnostic = self.run_mystical_diagnostic()
        
        if diagnose_only:
            if self.system_diagnostic.wisdom_ready:
                self.console.print(
                    f"\n{EMOJIS['star']} System is ready for enlightenment!",
                    style=COLORS['success']
                )
            else:
                self.console.print(
                    f"\n{EMOJIS['warning']} System needs attention before awakening.",
                    style=COLORS['warning']
                )
            return
        
        if not self.system_diagnostic.wisdom_ready:
            self.console.print(
                f"\n{EMOJIS['cross']} Cannot proceed. Fix the issues above first.",
                style=COLORS['error']
            )
            sys.exit(1)
        
        # Phase 2: Neural Training (if needed)
        if not self.system_diagnostic.model_trained or force_train:
            console.rule(f"[bold magenta]{EMOJIS['brain']} PHASE 2: NEURAL ENLIGHTENMENT {EMOJIS['brain']}")
            if not self.enlighten_neural_network():
                self.console.print(
                    "Failed to achieve enlightenment. Check your data scrolls!",
                    style=COLORS['error']
                )
                sys.exit(1)
        
        # Phase 3: Portal Activation
        console.rule(f"[bold cyan]{EMOJIS['pharmacy']} PHASE 3: PORTAL MANIFESTATION {EMOJIS['pharmacy']}")
        self.activate_pharma_portal(port)


def main():
    parser = argparse.ArgumentParser(
        description='🧬 Pharma-Mind: The Smart Drug Review Oracle',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples of pharmaceutical rituals:
  python pharma_mind.py                           # Awaken with existing wisdom
  python pharma_mind.py --enlighten               # Re-forge neural pathways
  python pharma_mind.py --portal 8080             # Open a different gateway
  python pharma_mind.py --diagnose                # Check system health
        """
    )
    
    parser.add_argument(
        '--enlighten', 
        action='store_true',
        help='Force neural network re-forging'
    )
    parser.add_argument(
        '--portal', 
        type=int, 
        default=5000,
        help='Port for the wisdom gateway (default: 5000)'
    )
    parser.add_argument(
        '--diagnose', 
        action='store_true',
        help='Perform mystical system diagnostic only'
    )
    
    args = parser.parse_args()
    
    # Initialize the grand conductor
    pharma_mind = PharmaMindLauncher()
    
    # Perform the grand ritual
    pharma_mind.perform_ritual(
        force_train=args.enlighten,
        port=args.portal,
        diagnose_only=args.diagnose
    )


if __name__ == "__main__":
    # Check for Rich library before starting
    try:
        import rich
    except ImportError:
        print("🌟 Installing the magical Rich library...")
        import subprocess
        subprocess.check_call([sys.executable, "-m", "pip", "install", "rich"])
        print("✨ Rich library installed! Restarting PHARMA-MIND...")
        os.execv(sys.executable, ['python'] + sys.argv)
    
    main()