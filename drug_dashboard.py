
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
    text = re.sub(r'[^a-zA-Z\s]', '', text)
    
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
