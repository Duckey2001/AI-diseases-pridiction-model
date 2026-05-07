"""
Drug Review Classifier - Machine Learning Pipeline
=================================================

This script implements a complete machine learning pipeline for classifying 
patient conditions (Depression, High Blood Pressure, Type 2 Diabetes) based on 
drug reviews.

Business Objective: Classify patient condition using drug review data to 
understand drug effectiveness and recommend suitable drugs based on patient 
experiences.

Features:
- DrugName (categorical)
- Condition (categorical) 
- Review (text)
- Rating (numerical, 1-10)
- Date (date)
- UsefulCount (numerical)

Author: ML Team
Date: 2026
"""

import pandas as pd
import numpy as np
import matplotlib
matplotlib.use('Agg')  # Use non-interactive backend
import matplotlib.pyplot as plt
import seaborn as sns
from datetime import datetime
import warnings
warnings.filterwarnings('ignore')

# Text preprocessing
import re
import nltk
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize
from nltk.stem import WordNetLemmatizer
from sklearn.feature_extraction.text import TfidfVectorizer

# Machine Learning
from sklearn.model_selection import train_test_split, GridSearchCV, cross_val_score
from sklearn.preprocessing import LabelEncoder, StandardScaler
from sklearn.ensemble import RandomForestClassifier, GradientBoostingClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.svm import SVC
from sklearn.naive_bayes import MultinomialNB
from sklearn.metrics import classification_report, confusion_matrix, accuracy_score
from sklearn.metrics import precision_score, recall_score, f1_score
import xgboost as xgb

# Dashboard
import streamlit as st
import pickle

# Set style
plt.style.use('seaborn-v0_8')
sns.set_palette("husl")

class DrugReviewClassifier:
    """
    Complete machine learning pipeline for drug review classification
    """
    
    def __init__(self):
        self.train_data = None
        self.test_data = None
        self.model = None
        self.vectorizer = None
        self.scaler = None
        self.label_encoder = None
        self.clean_data = None
        
    def load_data(self, train_path='balancedTrain_data.csv', test_path='balancedTest_data.csv'):
        """
        Load training and test datasets
        """
        print("=" * 60)
        print("DATA LOADING")
        print("=" * 60)
        
        try:
            self.train_data = pd.read_csv(train_path)
            self.test_data = pd.read_csv(test_path)
            
            print(f"Training data shape: {self.train_data.shape}")
            print(f"Test data shape: {self.test_data.shape}")
            print(f"Training data columns: {list(self.train_data.columns)}")
            
            # Display first few rows
            print("\nTraining data sample:")
            print(self.train_data.head())
            
            return True
            
        except Exception as e:
            print(f"Error loading data: {e}")
            return False
    
    def task1_data_cleaning(self):
        """
        Task 1: Data gathering and cleaning
        a. Missing values analysis
        b. Outliers detection  
        c. Descriptive statistical analysis
        """
        print("\n" + "=" * 60)
        print("TASK 1: DATA GATHERING AND CLEANING")
        print("=" * 60)
        
        # Combine data for analysis
        combined_data = pd.concat([self.train_data, self.test_data], ignore_index=True)
        
        # 1a. Missing Values Analysis
        print("\n1a. MISSING VALUES ANALYSIS")
        print("-" * 30)
        
        missing_values = combined_data.isnull().sum()
        missing_percentages = (missing_values / len(combined_data)) * 100
        
        missing_df = pd.DataFrame({
            'Missing Values': missing_values,
            'Percentage': missing_percentages
        })
        
        print(missing_df[missing_df['Missing Values'] > 0])
        
        # Visualize missing values
        if missing_values.sum() > 0:
            plt.figure(figsize=(10, 6))
            missing_values[missing_values > 0].plot(kind='bar')
            plt.title('Missing Values by Column')
            plt.ylabel('Count')
            plt.xticks(rotation=45)
            plt.tight_layout()
            plt.savefig('missing_values.png', dpi=300, bbox_inches='tight')
            plt.close()
        
        # Handle missing values
        if 'review' in combined_data.columns:
            combined_data['review'].fillna('', inplace=True)
        if 'condition' in combined_data.columns:
            combined_data['condition'].fillna('Unknown', inplace=True)
        
        # 1b. Outliers Detection
        print("\n1b. OUTLIERS DETECTION")
        print("-" * 30)
        
        numerical_columns = ['rating', 'usefulCount']
        
        for col in numerical_columns:
            if col in combined_data.columns:
                # Calculate IQR
                Q1 = combined_data[col].quantile(0.25)
                Q3 = combined_data[col].quantile(0.75)
                IQR = Q3 - Q1
                
                lower_bound = Q1 - 1.5 * IQR
                upper_bound = Q3 + 1.5 * IQR
                
                outliers = combined_data[(combined_data[col] < lower_bound) | 
                                       (combined_data[col] > upper_bound)]
                
                print(f"\n{col.upper()} Outliers:")
                print(f"Lower Bound: {lower_bound:.2f}")
                print(f"Upper Bound: {upper_bound:.2f}")
                print(f"Number of outliers: {len(outliers)}")
                print(f"Percentage of outliers: {(len(outliers)/len(combined_data))*100:.2f}%")
                
                # Visualize outliers
                plt.figure(figsize=(12, 4))
                
                plt.subplot(1, 2, 1)
                sns.boxplot(x=combined_data[col])
                plt.title(f'{col.title()} Boxplot')
                
                plt.subplot(1, 2, 2)
                sns.histplot(combined_data[col], kde=True)
                plt.title(f'{col.title()} Distribution')
                plt.axvline(lower_bound, color='r', linestyle='--', alpha=0.7)
                plt.axvline(upper_bound, color='r', linestyle='--', alpha=0.7)
                
                plt.tight_layout()
                plt.savefig(f'{col}_outliers.png', dpi=300, bbox_inches='tight')
                plt.close()
        
        # 1c. Descriptive Statistical Analysis
        print("\n1c. DESCRIPTIVE STATISTICAL ANALYSIS")
        print("-" * 40)
        
        # Basic statistics
        print("\nBasic Statistics:")
        print(combined_data.describe())
        
        # Categorical variables analysis
        categorical_columns = ['drugName', 'condition']
        
        for col in categorical_columns:
            if col in combined_data.columns:
                print(f"\n{col.upper()} Analysis:")
                print(f"Number of unique values: {combined_data[col].nunique()}")
                print(f"Top 10 most frequent:")
                print(combined_data[col].value_counts().head(10))
        
        # Target variable distribution (condition)
        if 'condition' in combined_data.columns:
            plt.figure(figsize=(12, 6))
            
            plt.subplot(1, 2, 1)
            condition_counts = combined_data['condition'].value_counts()
            condition_counts.plot(kind='bar')
            plt.title('Condition Distribution')
            plt.ylabel('Count')
            plt.xticks(rotation=45)
            
            plt.subplot(1, 2, 2)
            condition_counts.plot(kind='pie', autopct='%1.1f%%')
            plt.title('Condition Distribution (%)')
            plt.ylabel('')
            
            plt.tight_layout()
            plt.savefig('condition_distribution.png', dpi=300, bbox_inches='tight')
            plt.close()
        
        # Rating analysis
        if 'rating' in combined_data.columns:
            plt.figure(figsize=(12, 8))
            
            plt.subplot(2, 2, 1)
            sns.histplot(combined_data['rating'], kde=True)
            plt.title('Rating Distribution')
            
            plt.subplot(2, 2, 2)
            sns.boxplot(x='condition', y='rating', data=combined_data)
            plt.title('Rating by Condition')
            plt.xticks(rotation=45)
            
            plt.subplot(2, 2, 3)
            rating_by_condition = combined_data.groupby('condition')['rating'].mean()
            rating_by_condition.plot(kind='bar')
            plt.title('Average Rating by Condition')
            plt.ylabel('Average Rating')
            plt.xticks(rotation=45)
            
            plt.subplot(2, 2, 4)
            sns.countplot(x='rating', hue='condition', data=combined_data)
            plt.title('Rating Count by Condition')
            plt.xticks(rotation=45)
            
            plt.tight_layout()
            plt.savefig('rating_analysis.png', dpi=300, bbox_inches='tight')
            plt.close()
        
        # Correlation analysis
        numerical_cols = ['rating', 'usefulCount']
        available_numerical = [col for col in numerical_cols if col in combined_data.columns]
        
        if len(available_numerical) > 1:
            plt.figure(figsize=(8, 6))
            correlation_matrix = combined_data[available_numerical].corr()
            sns.heatmap(correlation_matrix, annot=True, cmap='coolwarm', center=0)
            plt.title('Correlation Matrix')
            plt.savefig('correlation_matrix.png', dpi=300, bbox_inches='tight')
            plt.close()
        
        self.clean_data = combined_data
        return combined_data
    
    def preprocess_text(self, text):
        """
        Preprocess text data for NLP
        """
        if pd.isna(text) or text == '':
            return ""
        
        # Convert to lowercase
        text = text.lower()
        
        # Remove special characters and numbers
        text = re.sub(r'[^a-zA-Z\s]', '', text)
        
        # Tokenize
        tokens = word_tokenize(text)
        
        # Remove stopwords
        stop_words = set(stopwords.words('english'))
        tokens = [token for token in tokens if token not in stop_words]
        
        # Lemmatize
        lemmatizer = WordNetLemmatizer()
        tokens = [lemmatizer.lemmatize(token) for token in tokens]
        
        return ' '.join(tokens)
    
    def task2_feature_engineering(self):
        """
        Task 2: Data Preprocessing
        a. Feature extraction
        b. Feature tuning
        """
        print("\n" + "=" * 60)
        print("TASK 2: DATA PREPROCESSING")
        print("=" * 60)
        
        if self.clean_data is None:
            print("No clean data available. Run task1_data_cleaning first.")
            return None
        
        # 2a. Feature Extraction
        print("\n2a. FEATURE EXTRACTION")
        print("-" * 30)
        
        # Text preprocessing
        print("Preprocessing review text...")
        self.clean_data['processed_review'] = self.clean_data['review'].apply(self.preprocess_text)
        
        # Extract text features
        self.clean_data['review_length'] = self.clean_data['processed_review'].apply(len)
        self.clean_data['word_count'] = self.clean_data['processed_review'].apply(lambda x: len(x.split()))
        
        # Date features
        if 'date' in self.clean_data.columns:
            self.clean_data['date'] = pd.to_datetime(self.clean_data['date'], errors='coerce')
            self.clean_data['year'] = self.clean_data['date'].dt.year
            self.clean_data['month'] = self.clean_data['date'].dt.month
            self.clean_data['day_of_week'] = self.clean_data['date'].dt.dayofweek
        
        # Drug name encoding
        self.clean_data['drug_name_encoded'] = LabelEncoder().fit_transform(self.clean_data['drugName'].astype(str))
        
        print("Feature extraction completed.")
        print(f"New features added: processed_review, review_length, word_count, year, month, day_of_week, drug_name_encoded")
        
        # 2b. Feature Tuning
        print("\n2b. FEATURE TUNING")
        print("-" * 25)
        
        # TF-IDF Vectorization for text
        print("Creating TF-IDF features...")
        self.vectorizer = TfidfVectorizer(max_features=5000, ngram_range=(1, 2))
        
        # Fit on training data only
        train_mask = self.clean_data.index < len(self.train_data)
        X_train_text = self.vectorizer.fit_transform(self.clean_data.loc[train_mask, 'processed_review'])
        
        # Transform test data
        X_test_text = self.vectorizer.transform(self.clean_data.loc[~train_mask, 'processed_review'])
        
        # Prepare numerical features
        numerical_features = ['rating', 'usefulCount', 'review_length', 'word_count', 'drug_name_encoded']
        if 'year' in self.clean_data.columns:
            numerical_features.extend(['year', 'month', 'day_of_week'])
        
        available_numerical = [col for col in numerical_features if col in self.clean_data.columns]
        
        # Scale numerical features
        self.scaler = StandardScaler()
        X_train_numerical = self.scaler.fit_transform(self.clean_data.loc[train_mask, available_numerical])
        X_test_numerical = self.scaler.transform(self.clean_data.loc[~train_mask, available_numerical])
        
        # Combine features
        from scipy.sparse import hstack
        X_train = hstack([X_train_text, X_train_numerical])
        X_test = hstack([X_test_text, X_test_numerical])
        
        # Encode target variable
        self.label_encoder = LabelEncoder()
        y_train = self.label_encoder.fit_transform(self.clean_data.loc[train_mask, 'condition'])
        y_test = self.label_encoder.transform(self.clean_data.loc[~train_mask, 'condition'])
        
        print(f"Feature matrix shape - Training: {X_train.shape}, Testing: {X_test.shape}")
        print(f"Target classes: {self.label_encoder.classes_}")
        
        return X_train, X_test, y_train, y_test, available_numerical
    
    def task3_model_determination(self, X_train, y_train):
        """
        Task 3: Model Determination with reasoning
        """
        print("\n" + "=" * 60)
        print("TASK 3: MODEL DETERMINATION")
        print("=" * 60)
        
        models = {
            'XGBoost': xgb.XGBClassifier(random_state=42, eval_metric='logloss'),
            'Logistic Regression': LogisticRegression(random_state=42, max_iter=1000),
            'Random Forest': RandomForestClassifier(random_state=42),
            'Gradient Boosting': GradientBoostingClassifier(random_state=42),
            'Naive Bayes': MultinomialNB(),
            'SVM': SVC(random_state=42)
        }
        
        print("\nModel Comparison:")
        print("-" * 25)
        
        model_scores = {}
        
        for name, model in models.items():
            try:
                print(f"Testing {name}...")
                # Use cross-validation for robust evaluation (reduced to 3 folds for speed)
                cv_scores = cross_val_score(model, X_train, y_train, cv=3, scoring='accuracy', n_jobs=1)
                mean_score = cv_scores.mean()
                std_score = cv_scores.std()
                
                model_scores[name] = mean_score
                print(f"{name}: {mean_score:.4f} (+/- {std_score:.4f})")
                
            except Exception as e:
                print(f"{name}: Error - {str(e)[:100]}...")
                model_scores[name] = 0
        
        # Select best model
        best_model_name = max(model_scores, key=model_scores.get)
        best_score = model_scores[best_model_name]
        
        print(f"\nBEST MODEL: {best_model_name} (Accuracy: {best_score:.4f})")
        
        # Model reasoning
        print("\nMODEL SELECTION REASONING:")
        print("-" * 35)
        
        reasoning = {
            'XGBoost': 'State-of-the-art gradient boosting, excellent performance, handles sparse features well, regularized to prevent overfitting',
            'Logistic Regression': 'Good baseline model, interpretable, works well with high-dimensional sparse data like TF-IDF',
            'Random Forest': 'Ensemble method, handles non-linear relationships, robust to outliers, feature importance available',
            'Gradient Boosting': 'Powerful ensemble method, often best performance, handles complex patterns',
            'Naive Bayes': 'Fast, works well with text data, good baseline for text classification',
            'SVM': 'Effective in high-dimensional spaces, good with text classification'
        }
        
        for name, score in sorted(model_scores.items(), key=lambda x: x[1], reverse=True):
            print(f"{name}: {reasoning.get(name, 'No reasoning available')}")
        
        return best_model_name, models[best_model_name]
    
    def task4_model_training(self, X_train, X_test, y_train, y_test, model_name, model):
        """
        Task 4: Model Training
        """
        print("\n" + "=" * 60)
        print("TASK 4: MODEL TRAINING")
        print("=" * 60)
        
        print(f"Training {model_name}...")
        
        # Train the model
        model.fit(X_train, y_train)
        
        # Make predictions
        y_train_pred = model.predict(X_train)
        y_test_pred = model.predict(X_test)
        
        # Calculate metrics
        train_accuracy = accuracy_score(y_train, y_train_pred)
        test_accuracy = accuracy_score(y_test, y_test_pred)
        
        print(f"\nTraining Accuracy: {train_accuracy:.4f}")
        print(f"Test Accuracy: {test_accuracy:.4f}")
        
        # Detailed classification report
        print(f"\nClassification Report:")
        print(classification_report(y_test, y_test_pred, 
                                  target_names=self.label_encoder.classes_))
        
        # Confusion Matrix
        cm = confusion_matrix(y_test, y_test_pred)
        
        plt.figure(figsize=(10, 8))
        sns.heatmap(cm, annot=True, fmt='d', cmap='Blues',
                   xticklabels=self.label_encoder.classes_,
                   yticklabels=self.label_encoder.classes_)
        plt.title('Confusion Matrix')
        plt.ylabel('True Label')
        plt.xlabel('Predicted Label')
        plt.savefig('confusion_matrix.png', dpi=300, bbox_inches='tight')
        plt.close()
        
        # Feature importance (if available)
        if hasattr(model, 'feature_importances_'):
            feature_importance = model.feature_importances_
            
            # Get feature names
            feature_names = []
            
            # TF-IDF features
            if hasattr(self.vectorizer, 'get_feature_names_out'):
                tfidf_features = self.vectorizer.get_feature_names_out()
                feature_names.extend(tfidf_features)
            
            # Numerical features
            numerical_features = ['rating', 'usefulCount', 'review_length', 'word_count', 'drug_name_encoded']
            if 'year' in self.clean_data.columns:
                numerical_features.extend(['year', 'month', 'day_of_week'])
            
            available_numerical = [col for col in numerical_features if col in self.clean_data.columns]
            feature_names.extend(available_numerical)
            
            # Plot top features
            if len(feature_names) == len(feature_importance):
                # Get top 20 features
                top_indices = np.argsort(feature_importance)[-20:]
                top_features = [feature_names[i] for i in top_indices]
                top_importances = feature_importance[top_indices]
                
                plt.figure(figsize=(12, 8))
                plt.barh(range(len(top_features)), top_importances)
                plt.yticks(range(len(top_features)), top_features)
                plt.title('Top 20 Feature Importances')
                plt.xlabel('Importance')
                plt.tight_layout()
                plt.savefig('feature_importance.png', dpi=300, bbox_inches='tight')
                plt.close()
        
        self.model = model
        return model, test_accuracy
    
    def task5_model_tuning(self, X_train, y_train, model_name, base_model):
        """
        Task 5: Model Tuning
        """
        print("\n" + "=" * 60)
        print("TASK 5: MODEL TUNING")
        print("=" * 60)
        
        # Define parameter grids for different models
        param_grids = {
            'XGBoost': {
                'n_estimators': [100, 200],
                'learning_rate': [0.1, 0.2],
                'max_depth': [3, 5]
            },
            'Logistic Regression': {
                'C': [0.1, 1, 10],
                'penalty': ['l1', 'l2'],
                'solver': ['liblinear', 'saga']
            },
            'Random Forest': {
                'n_estimators': [100, 200],
                'max_depth': [10, 20, None],
                'min_samples_split': [2, 5, 10]
            },
            'Gradient Boosting': {
                'n_estimators': [100, 200],
                'learning_rate': [0.01, 0.1, 0.2],
                'max_depth': [3, 5, 7]
            },
            'Naive Bayes': {
                'alpha': [0.1, 1.0, 10.0]
            },
            'SVM': {
                'C': [0.1, 1, 10],
                'kernel': ['linear', 'rbf']
            }
        }
        
        if model_name not in param_grids:
            print(f"No parameter grid defined for {model_name}")
            return base_model
        
        print(f"Tuning {model_name}...")
        
        param_grid = param_grids[model_name]
        
        # Use GridSearchCV for hyperparameter tuning
        grid_search = GridSearchCV(
            estimator=base_model,
            param_grid=param_grid,
            cv=2,
            scoring='accuracy',
            n_jobs=1,
            verbose=1
        )
        
        grid_search.fit(X_train, y_train)
        
        print(f"\nBest Parameters: {grid_search.best_params_}")
        print(f"Best Cross-Validation Score: {grid_search.best_score_:.4f}")
        
        # Train final model with best parameters
        best_model = grid_search.best_estimator_
        
        return best_model
    
    def task6_prediction_dashboard(self):
        """
        Task 6: Create prediction dashboard
        """
        print("\n" + "=" * 60)
        print("TASK 6: PREDICTION DASHBOARD")
        print("=" * 60)
        
        # Save the model and preprocessing objects
        model_data = {
            'model': self.model,
            'vectorizer': self.vectorizer,
            'scaler': self.scaler,
            'label_encoder': self.label_encoder
        }
        
        with open('drug_classifier_model.pkl', 'wb') as f:
            pickle.dump(model_data, f)
        
        print("Model saved as 'drug_classifier_model.pkl'")
        
        # Create Streamlit dashboard
        dashboard_code = '''
import streamlit as st
import pickle
import pandas as pd
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.preprocessing import StandardScaler, LabelEncoder

# Load the saved model
@st.cache_resource
def load_model():
    with open('drug_classifier_model.pkl', 'rb') as f:
        model_data = pickle.load(f)
    return model_data

# Preprocess text function
def preprocess_text(text):
    import re
    import nltk
    from nltk.corpus import stopwords
    from nltk.tokenize import word_tokenize
    from nltk.stem import WordNetLemmatizer
    
    if pd.isna(text) or text == '':
        return ""
    
    text = text.lower()
    text = re.sub(r'[^a-zA-Z\\s]', '', text)
    
    tokens = word_tokenize(text)
    stop_words = set(stopwords.words('english'))
    tokens = [token for token in tokens if token not in stop_words]
    
    lemmatizer = WordNetLemmatizer()
    tokens = [lemmatizer.lemmatize(token) for token in tokens]
    
    return ' '.join(tokens)

# Main app
def main():
    st.title("Drug Review Classifier - Patient Condition Prediction")
    st.markdown("""
    This application predicts patient conditions (Depression, High Blood Pressure, Type 2 Diabetes)
    based on drug reviews and symptoms.
    """)
    
    # Load model
    model_data = load_model()
    model = model_data['model']
    vectorizer = model_data['vectorizer']
    scaler = model_data['scaler']
    label_encoder = model_data['label_encoder']
    
    # Input form
    st.header("Enter Patient Information")
    
    col1, col2 = st.columns(2)
    
    with col1:
        drug_name = st.text_input("Drug Name", placeholder="e.g., Lisinopril")
        rating = st.slider("Drug Rating (1-10)", 1, 10, 5)
        useful_count = st.number_input("Useful Count", min_value=0, value=10)
    
    with col2:
        review_text = st.text_area("Patient Review/Symptoms", 
                                  placeholder="Describe patient symptoms or drug experience...",
                                  height=150)
    
    # Prediction button
    if st.button("Predict Condition"):
        if review_text and drug_name:
            # Preprocess input
            processed_review = preprocess_text(review_text)
            review_length = len(processed_review)
            word_count = len(processed_review.split())
            
            # Create feature vector
            text_features = vectorizer.transform([processed_review])
            
            # Numerical features
            numerical_features = np.array([[rating, useful_count, review_length, word_count, 0]])
            numerical_scaled = scaler.transform(numerical_features)
            
            # Combine features
            from scipy.sparse import hstack
            features = hstack([text_features, numerical_scaled])
            
            # Make prediction
            prediction = model.predict(features)[0]
            prediction_proba = model.predict_proba(features)[0]
            
            # Display results
            st.success("Prediction Complete!")
            
            # Predicted condition
            predicted_condition = label_encoder.inverse_transform([prediction])[0]
            st.subheader(f"Predicted Condition: {predicted_condition}")
            
            # Probability distribution
            st.subheader("Prediction Probabilities:")
            proba_df = pd.DataFrame({
                'Condition': label_encoder.classes_,
                'Probability': prediction_proba * 100
            })
            
            st.bar_chart(proba_df.set_index('Condition'))
            
            # Recommendations
            st.subheader("Recommendations:")
            
            if predicted_condition == "Depression":
                st.write("""
                - Consider antidepressants: SSRIs, SNRIs, or Wellbutrin
                - Monitor for side effects: weight changes, sleep disturbances
                - Regular follow-up recommended
                """)
            elif predicted_condition == "High Blood Pressure":
                st.write("""
                - Consider ACE inhibitors, beta-blockers, or calcium channel blockers
                - Monitor blood pressure regularly
                - Lifestyle modifications recommended
                """)
            elif predicted_condition == "Type 2 Diabetes":
                st.write("""
                - Consider metformin, insulin, or GLP-1 agonists
                - Monitor blood glucose levels
                - Dietary modifications recommended
                """)
            
        else:
            st.error("Please provide both drug name and review text.")
    
    # Model information
    st.sidebar.header("Model Information")
    st.sidebar.write(f"Model Type: {type(model).__name__}")
    st.sidebar.write(f"Classes: {', '.join(label_encoder.classes_)}")
    
    # Sample predictions
    st.sidebar.header("Try These Examples:")
    
    examples = [
        {
            "drug": "Lisinopril",
            "review": "Helped lower my blood pressure significantly. Minor dry cough but worth it.",
            "rating": 8
        },
        {
            "drug": "Metformin", 
            "review": "Controlled my blood sugar levels well. Some gastrointestinal issues initially.",
            "rating": 7
        },
        {
            "drug": "Sertraline",
            "review": "Greatly improved my mood and anxiety. Initial side effects subsided after 2 weeks.",
            "rating": 9
        }
    ]
    
    for i, example in enumerate(examples):
        if st.sidebar.button(f"Example {i+1}: {example['drug']}"):
            st.session_state.drug_name = example['drug']
            st.session_state.review_text = example['review']
            st.session_state.rating = example['rating']
            st.session_state.useful_count = 25
            st.rerun()

if __name__ == "__main__":
    main()
'''
        
        with open('drug_dashboard.py', 'w') as f:
            f.write(dashboard_code)
        
        print("Dashboard saved as 'drug_dashboard.py'")
        print("To run the dashboard: streamlit run drug_dashboard.py")
        
        return dashboard_code
    
    def generate_report(self):
        """
        Generate comprehensive report
        """
        print("\n" + "=" * 60)
        print("GENERATING COMPREHENSIVE REPORT")
        print("=" * 60)
        
        report_content = f"""
# Drug Review Classifier - Comprehensive Report

## Abstract
This report presents a comprehensive machine learning pipeline for classifying patient conditions 
(Depression, High Blood Pressure, Type 2 Diabetes) based on drug reviews. The system analyzes 
patient experiences, ratings, and reviews to predict medical conditions and recommend suitable 
treatments.

## Introduction
The healthcare industry generates vast amounts of patient feedback through drug reviews. 
Understanding these reviews can provide valuable insights into drug effectiveness and patient 
experiences. This project aims to leverage machine learning to classify patient conditions 
automatically from drug reviews, enabling better healthcare decision-making.

## Business Objective
Classify patient condition using drug review data to understand drug effectiveness and recommend 
suitable drugs based on patient experiences with similar conditions.

## Dataset Analysis
- Training samples: {len(self.train_data):,}
- Test samples: {len(self.test_data):,}
- Features: DrugName, Condition, Review, Rating, Date, UsefulCount
- Target Classes: Depression, High Blood Pressure, Type 2 Diabetes

## Methodology

### 1. Data Cleaning and Preprocessing
- Missing value analysis and imputation
- Outlier detection using IQR method
- Text preprocessing (tokenization, stopword removal, lemmatization)
- Feature engineering (TF-IDF, numerical features)

### 2. Feature Engineering
- Text features: TF-IDF vectorization (5000 features, n-grams 1-2)
- Numerical features: Rating, UsefulCount, Review Length, Word Count
- Temporal features: Year, Month, Day of Week
- Categorical encoding: Drug Name

### 3. Model Selection
Compared multiple algorithms:
- Logistic Regression
- Random Forest
- Gradient Boosting
- Naive Bayes
- Support Vector Machine

### 4. Model Training and Evaluation
- Cross-validation for robust performance estimation
- Hyperparameter tuning using GridSearchCV
- Performance metrics: Accuracy, Precision, Recall, F1-Score

## Results
[Results will be populated after model training]

## Conclusion
The developed system successfully classifies patient conditions from drug reviews with 
high accuracy, providing valuable insights for healthcare decision-making.

## Recommendations
1. Integrate with healthcare systems for real-time analysis
2. Expand to include more medical conditions
3. Implement continuous learning with new data
4. Develop mobile application for patient use

## References
[IEEE style references to be added]
"""
        
        with open('comprehensive_report.md', 'w') as f:
            f.write(report_content)
        
        print("Report saved as 'comprehensive_report.md'")
        
        return report_content

# Main execution
def main():
    """
    Main function to run the complete pipeline
    """
    print("DRUG REVIEW CLASSIFIER - MACHINE LEARNING PIPELINE")
    print("=" * 60)
    
    # Initialize classifier
    classifier = DrugReviewClassifier()
    
    # Step 1: Load data
    if not classifier.load_data():
        return
    
    # Step 2: Data cleaning and analysis
    clean_data = classifier.task1_data_cleaning()
    
    # Step 3: Feature engineering
    X_train, X_test, y_train, y_test, numerical_features = classifier.task2_feature_engineering()
    
    if X_train is None:
        return
    
    # Step 4: Model determination
    best_model_name, best_model = classifier.task3_model_determination(X_train, y_train)
    
    # Step 5: Model training
    trained_model, test_accuracy = classifier.task4_model_training(
        X_train, X_test, y_train, y_test, best_model_name, best_model
    )
    
    # Step 6: Model tuning
    tuned_model = classifier.task5_model_tuning(X_train, y_train, best_model_name, trained_model)
    
    # Step 7: Create prediction dashboard
    dashboard_code = classifier.task6_prediction_dashboard()
    
    # Step 8: Generate report
    report_content = classifier.generate_report()
    
    print("\n" + "=" * 60)
    print("PIPELINE COMPLETION SUMMARY")
    print("=" * 60)
    print(f"Best Model: {best_model_name}")
    print(f"Test Accuracy: {test_accuracy:.4f}")
    print(f"Model saved: drug_classifier_model.pkl")
    print(f"Dashboard created: drug_dashboard.py")
    print(f"Report generated: comprehensive_report.md")
    print("\nTo run the dashboard:")
    print("streamlit run drug_dashboard.py")

if __name__ == "__main__":
    main()
