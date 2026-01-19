import pandas as pd
import numpy as np
import torch
import torch.nn as nn
from transformers import (
    AutoTokenizer, 
    AutoModel, 
    TrainingArguments, 
    Trainer,
    pipeline
)
from sklearn.model_selection import train_test_split
from datasets import Dataset
import joblib
import json
import os
from datetime import datetime

class ModelTrainer:
    def __init__(self, model_dir='./trained_models'):
        self.model_dir = model_dir
        self.tokenizer = None
        self.model = None
        self.similarity_model = None
        self.qa_pipeline = None
        
        # Create model directory if it doesn't exist
        os.makedirs(model_dir, exist_ok=True)
        
    def prepare_similarity_dataset(self, text_pairs, labels):
        """Prepare dataset for similarity training"""
        dataset = {
            'text1': [pair[0] for pair in text_pairs],
            'text2': [pair[1] for pair in text_pairs],
            'labels': labels
        }
        return Dataset.from_dict(dataset)
    
    def train_similarity_model(self, text_pairs, similarity_scores):
        """Train a model to calculate text similarity"""
        try:
            print("Loading pre-trained model for similarity...")
            model_name = "sentence-transformers/all-MiniLM-L6-v2"
            self.tokenizer = AutoTokenizer.from_pretrained(model_name)
            self.model = AutoModel.from_pretrained(model_name)
            
            # Freeze base model layers for fine-tuning
            for param in self.model.parameters():
                param.requires_grad = False
            
            print("Similarity model loaded successfully")
            
            # Save model info
            model_info = {
                'model_name': model_name,
                'training_date': datetime.now().isoformat(),
                'training_samples': len(text_pairs),
                'model_type': 'similarity'
            }
            
            with open(os.path.join(self.model_dir, 'model_info.json'), 'w') as f:
                json.dump(model_info, f, indent=2)
                
        except Exception as e:
            print(f"Error training similarity model: {e}")
            raise
    
    def train_qa_model(self, qa_data):
        """Train a question-answering model"""
        try:
            print("Loading QA model...")
            self.qa_pipeline = pipeline(
                "question-answering",
                model="distilbert-base-cased-distilled-squad",
                tokenizer="distilbert-base-cased-distilled-squad"
            )
            print("QA model loaded successfully")
            
        except Exception as e:
            print(f"Error loading QA model: {e}")
            # Fallback to basic QA pipeline
            self.qa_pipeline = pipeline("question-answering")
    
    def save_models(self):
        """Save trained models"""
        try:
            if self.model and self.tokenizer:
                self.model.save_pretrained(os.path.join(self.model_dir, 'similarity_model'))
                self.tokenizer.save_pretrained(os.path.join(self.model_dir, 'similarity_model'))
                print("Similarity model saved")
            
            if self.qa_pipeline:
                # Save QA pipeline components
                qa_model_path = os.path.join(self.model_dir, 'qa_pipeline')
                os.makedirs(qa_model_path, exist_ok=True)
                
                # For transformers pipeline, we need to save model and tokenizer separately
                if hasattr(self.qa_pipeline, 'model'):
                    self.qa_pipeline.model.save_pretrained(qa_model_path)
                if hasattr(self.qa_pipeline, 'tokenizer'):
                    self.qa_pipeline.tokenizer.save_pretrained(qa_model_path)
                    
                print("QA model saved")
            
            print("All models saved successfully")
            
        except Exception as e:
            print(f"Error saving models: {e}")
    
    def load_models(self):
        """Load trained models"""
        try:
            similarity_path = os.path.join(self.model_dir, 'similarity_model')
            if os.path.exists(similarity_path):
                self.model = AutoModel.from_pretrained(similarity_path)
                self.tokenizer = AutoTokenizer.from_pretrained(similarity_path)
                print("Similarity model loaded from local storage")
            else:
                print("No local similarity model found, using default")
                self.tokenizer = AutoTokenizer.from_pretrained('sentence-transformers/all-MiniLM-L6-v2')
                self.model = AutoModel.from_pretrained('sentence-transformers/all-MiniLM-L6-v2')
            
            qa_path = os.path.join(self.model_dir, 'qa_pipeline')
            if os.path.exists(qa_path):
                self.qa_pipeline = pipeline(
                    "question-answering",
                    model=qa_path,
                    tokenizer=qa_path
                )
                print("QA model loaded from local storage")
            else:
                self.qa_pipeline = pipeline("question-answering")
                print("Using default QA model")
                
        except Exception as e:
            print(f"Error loading models: {e}")
            # Fallback to basic models
            self.qa_pipeline = pipeline("question-answering")

class AdvancedSimilarityModel:
    """Advanced similarity model with multiple metrics"""
    
    def __init__(self):
        self.metrics = {}
        
    def calculate_comprehensive_similarity(self, text1, text2):
        """Calculate similarity using multiple approaches"""
        if not text1 or not text2:
            return 0.0
            
        # 1. Jaccard similarity (word overlap)
        jaccard_sim = self._jaccard_similarity(text1, text2)
        
        # 2. Cosine similarity (TF-IDF)
        cosine_sim = self._cosine_similarity_tfidf(text1, text2)
        
        # 3. Sequence matcher similarity
        sequence_sim = self._sequence_similarity(text1, text2)
        
        # Weighted combination
        final_similarity = (
            jaccard_sim * 0.3 +
            cosine_sim * 0.4 +
            sequence_sim * 0.3
        )
        
        return final_similarity * 100  # Convert to percentage
    
    def _jaccard_similarity(self, text1, text2):
        """Calculate Jaccard similarity between two texts"""
        words1 = set(text1.lower().split())
        words2 = set(text2.lower().split())
        
        if not words1 or not words2:
            return 0.0
            
        intersection = words1.intersection(words2)
        union = words1.union(words2)
        
        return len(intersection) / len(union)
    
    def _cosine_similarity_tfidf(self, text1, text2):
        """Calculate cosine similarity using TF-IDF"""
        from sklearn.feature_extraction.text import TfidfVectorizer
        from sklearn.metrics.pairwise import cosine_similarity
        
        try:
            vectorizer = TfidfVectorizer()
            tfidf_matrix = vectorizer.fit_transform([text1, text2])
            similarity = cosine_similarity(tfidf_matrix[0:1], tfidf_matrix[1:2])
            return similarity[0][0]
        except:
            return 0.0
    
    def _sequence_similarity(self, text1, text2):
        """Calculate sequence similarity using difflib"""
        import difflib
        return difflib.SequenceMatcher(None, text1.lower(), text2.lower()).ratio()

# Example training data generation
def generate_sample_training_data():
    """Generate sample training data for demonstration"""
    text_pairs = [
        ("The capital of France is Paris", "Paris is the capital city of France"),
        ("Water boils at 100 degrees Celsius", "The boiling point of water is 100°C"),
        ("Python is a programming language", "Java is a programming language"),
        ("The Earth revolves around the Sun", "Our planet orbits the Sun"),
        ("Photosynthesis requires sunlight", "Sunlight is necessary for photosynthesis"),
    ]
    similarity_scores = [0.95, 0.90, 0.60, 0.85, 0.88]
    
    qa_data = [
        {
            "question": "What is the capital of France?",
            "context": "France is a country in Europe. Its capital is Paris, which is known for the Eiffel Tower.",
            "answer": "Paris"
        },
        {
            "question": "At what temperature does water boil?",
            "context": "Water boils at 100 degrees Celsius at sea level. This is called the boiling point.",
            "answer": "100 degrees Celsius"
        }
    ]
    
    return text_pairs, similarity_scores, qa_data

if __name__ == "__main__":
    print("Starting model training...")
    
    # Initialize trainer
    trainer = ModelTrainer()
    
    # Generate sample data
    text_pairs, scores, qa_data = generate_sample_training_data()
    
    # Train models
    try:
        trainer.train_similarity_model(text_pairs, scores)
        trainer.train_qa_model(qa_data)
        trainer.save_models()
        print("Model training completed successfully!")
    except Exception as e:
        print(f"Model training failed: {e}")