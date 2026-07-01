import pandas as pd
import re
import string
import joblib
import os
from sklearn.model_selection import train_test_split, cross_val_score
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
import numpy as np

# Get proper paths
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
PROJECT_ROOT = BASE_DIR  # train.py is in project root
DATASET_PATH = os.path.join(PROJECT_ROOT, "dataset", "customer_support_dataset.csv")
OUTPUT_DIR = os.path.join(PROJECT_ROOT, "backend")

def preprocess_text(text: str) -> str:
    """
    Preprocesses the input text:
    - Lowercase
    - Remove punctuation
    - Remove extra spaces
    - Remove stopwords
    
    IMPORTANT: This MUST match the preprocessing in main.py
    """
    if not isinstance(text, str):
        return ""
        
    # 1. Convert to lowercase
    text = text.lower()
    
    # 2. Remove punctuation
    translator = str.maketrans('', '', string.punctuation)
    text = text.translate(translator)
    
    # 3. Tokenize (split by space)
    tokens = text.split()
    
    # 4. Remove stopwords
    stopwords = {"is", "the", "and", "a", "an", "to", "i", "it", "this", "my"}
    filtered_tokens = [word for word in tokens if word not in stopwords]
    
    # 5. Join back to string
    cleaned_text = " ".join(filtered_tokens)
    
    return cleaned_text

def train_model():
    """
    Train intent classification model
    """
    print("=" * 70)
    print("TRAINING INTENT CLASSIFICATION MODEL")
    print("=" * 70)
    
    # 1. Load dataset
    print(f"\n1. Loading dataset from: {DATASET_PATH}")
    try:
        df = pd.read_csv(DATASET_PATH)
        print(f"✓ Dataset loaded successfully")
        print(f"  Total samples: {len(df)}")
    except FileNotFoundError:
        print(f"✗ ERROR: Dataset not found at {DATASET_PATH}")
        print("  Please make sure the dataset file exists")
        return
    except Exception as e:
        print(f"✗ ERROR loading dataset: {e}")
        return

    # 2. Check dataset structure
    print(f"\n2. Analyzing dataset...")
    print(f"  Columns: {list(df.columns)}")
    
    if 'text' not in df.columns or 'intent' not in df.columns:
        print("✗ ERROR: Dataset must have 'text' and 'intent' columns")
        return
    
    # Show class distribution
    print(f"\n  Intent distribution:")
    intent_counts = df['intent'].value_counts()
    for intent, count in intent_counts.items():
        print(f"    - {intent}: {count} samples")
    
    # 3. Preprocessing
    print(f"\n3. Preprocessing text...")
    df['cleaned_text'] = df['text'].apply(preprocess_text)
    
    # Remove empty cleaned texts
    original_len = len(df)
    df = df[df['cleaned_text'].str.len() > 0]
    if len(df) < original_len:
        print(f"  ⚠ Removed {original_len - len(df)} empty samples after preprocessing")
    
    print(f"✓ Preprocessed {len(df)} samples")
    
    # 4. Split Data
    print(f"\n4. Splitting data (80% train, 20% test)...")
    try:
        X_train, X_test, y_train, y_test = train_test_split(
            df['cleaned_text'], 
            df['intent'], 
            test_size=0.2, 
            random_state=42,
            stratify=df['intent']  # Ensures balanced split
        )
        print(f"✓ Split complete")
        print(f"  Training samples: {len(X_train)}")
        print(f"  Testing samples: {len(X_test)}")
    except Exception as e:
        print(f"✗ ERROR splitting data: {e}")
        return
    
    # 5. TF-IDF Vectorization
    print(f"\n5. Creating TF-IDF features...")
    print(f"  Configuration:")
    print(f"    - N-grams: 1-2 (captures phrases like 'reset password')")
    print(f"    - Max features: 5000")
    
    vectorizer = TfidfVectorizer(
        ngram_range=(1, 2),  # Unigrams and bigrams
        max_features=5000,
        min_df=2,  # Ignore terms that appear in less than 2 documents
        max_df=0.8  # Ignore terms that appear in more than 80% of documents
    )
    
    X_train_vec = vectorizer.fit_transform(X_train)
    X_test_vec = vectorizer.transform(X_test)
    
    print(f"✓ Vectorization complete")
    print(f"  Feature matrix shape: {X_train_vec.shape}")
    print(f"  Vocabulary size: {len(vectorizer.vocabulary_)}")
    
    # 6. Train Logistic Regression
    print(f"\n6. Training Logistic Regression model...")
    print(f"  Configuration:")
    print(f"    - Class weight: balanced (handles class imbalance)")
    print(f"    - Max iterations: 1000")
    print(f"    - Solver: lbfgs")
    
    model = LogisticRegression(
        class_weight='balanced',
        random_state=42,
        max_iter=1000,
        solver='lbfgs'
    )
    
    model.fit(X_train_vec, y_train)
    print(f"✓ Model trained")
    
    # 7. Cross-validation
    print(f"\n7. Performing 5-fold cross-validation...")
    cv_scores = cross_val_score(model, X_train_vec, y_train, cv=5, scoring='accuracy')
    print(f"✓ Cross-validation scores: {cv_scores}")
    print(f"  Mean CV Accuracy: {cv_scores.mean():.4f} (+/- {cv_scores.std() * 2:.4f})")
    
    # 8. Evaluate on test set
    print(f"\n8. Evaluating on test set...")
    predictions = model.predict(X_test_vec)
    probabilities = model.predict_proba(X_test_vec)
    
    accuracy = accuracy_score(y_test, predictions)
    
    print(f"\n" + "=" * 70)
    print(f"MODEL PERFORMANCE")
    print(f"=" * 70)
    print(f"Test Accuracy: {accuracy:.4f} ({accuracy*100:.2f}%)")
    print(f"\nClassification Report:")
    print(classification_report(y_test, predictions, zero_division=0))
    
    # Confusion Matrix
    print(f"\nConfusion Matrix:")
    cm = confusion_matrix(y_test, predictions)
    intents = sorted(df['intent'].unique())
    
    # Print confusion matrix with labels
    print("\n" + " " * 20, end="")
    for intent in intents:
        print(f"{intent[:12]:>14}", end="")
    print("\n")
    
    for i, intent in enumerate(intents):
        print(f"{intent[:18]:>20}", end="")
        for j in range(len(intents)):
            print(f"{cm[i][j]:>14}", end="")
        print()
    
    # 9. Feature importance (top predictive words for each class)
    print(f"\n9. Top predictive features per intent:")
    feature_names = vectorizer.get_feature_names_out()
    
    for i, intent in enumerate(model.classes_):
        # Get coefficients for this class
        coef = model.coef_[i]
        # Get top 10 features
        top_indices = np.argsort(coef)[-10:][::-1]
        top_features = [feature_names[idx] for idx in top_indices]
        print(f"\n  {intent}:")
        print(f"    {', '.join(top_features)}")
    
    # 10. Save Models
    print(f"\n10. Saving models...")
    
    # Ensure output directory exists
    if not os.path.exists(OUTPUT_DIR):
        os.makedirs(OUTPUT_DIR)
        print(f"  Created directory: {OUTPUT_DIR}")
    
    model_path = os.path.join(OUTPUT_DIR, "intent_model.pkl")
    vectorizer_path = os.path.join(OUTPUT_DIR, "vectorizer.pkl")
    
    joblib.dump(model, model_path)
    print(f"✓ Saved model to: {model_path}")
    print(f"  File size: {os.path.getsize(model_path) / 1024:.2f} KB")
    
    joblib.dump(vectorizer, vectorizer_path)
    print(f"✓ Saved vectorizer to: {vectorizer_path}")
    print(f"  File size: {os.path.getsize(vectorizer_path) / 1024:.2f} KB")
    
    print(f"\n" + "=" * 70)
    print(f"TRAINING COMPLETE!")
    print(f"=" * 70)
    print(f"\nNext steps:")
    print(f"  1. Index your documents: python backend/rag_index.py")
    print(f"  2. Start the server: python backend/main.py")

if __name__ == "__main__":
    train_model()
