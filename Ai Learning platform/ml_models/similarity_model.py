import torch
import torch.nn as nn
from transformers import AutoModel, AutoTokenizer
import numpy as np
from sklearn.metrics.pairwise import cosine_similarity
import re
import nltk
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize

try:
    nltk.data.find('tokenizers/punkt')
except LookupError:
    nltk.download('punkt')

try:
    nltk.data.find('corpora/stopwords')
except LookupError:
    nltk.download('stopwords')

class SimilarityModel:
    def __init__(self, model_name='sentence-transformers/all-MiniLM-L6-v2'):
        self.model_name = model_name
        self.tokenizer = None
        self.model = None
        self.stop_words = set(stopwords.words('english'))
        self.load_model()
    
    def load_model(self):
        """Load the pre-trained model and tokenizer"""
        try:
            self.tokenizer = AutoTokenizer.from_pretrained(self.model_name)
            self.model = AutoModel.from_pretrained(self.model_name)
            print(f"Loaded similarity model: {self.model_name}")
        except Exception as e:
            print(f"Error loading model: {e}")
            raise
    
    def get_embeddings(self, texts):
        """Get embeddings for a list of texts"""
        if not texts:
            return None
            
        try:
            # Tokenize texts
            inputs = self.tokenizer(
                texts, 
                padding=True, 
                truncation=True, 
                max_length=512, 
                return_tensors='pt'
            )
            
            # Get embeddings
            with torch.no_grad():
                outputs = self.model(**inputs)
                embeddings = outputs.last_hidden_state.mean(dim=1).numpy()
            
            return embeddings
        except Exception as e:
            print(f"Error getting embeddings: {e}")
            return None
    
    def calculate_similarity(self, text1, text2):
        """Calculate similarity between two texts"""
        if not text1 or not text2:
            return 0.0
            
        try:
            embeddings = self.get_embeddings([text1, text2])
            if embeddings is not None and len(embeddings) == 2:
                similarity = cosine_similarity(
                    embeddings[0].reshape(1, -1), 
                    embeddings[1].reshape(1, -1)
                )[0][0]
                return float(similarity * 100)
        except Exception as e:
            print(f"Error calculating similarity: {e}")
        
        # Fallback to basic similarity calculation
        return self._basic_similarity(text1, text2)
    
    def _basic_similarity(self, text1, text2):
        """Basic similarity calculation as fallback"""
        # Preprocess texts
        text1_clean = self._preprocess_text(text1)
        text2_clean = self._preprocess_text(text2)
        
        if not text1_clean or not text2_clean:
            return 0.0
        
        # Calculate Jaccard similarity
        words1 = set(text1_clean.split())
        words2 = set(text2_clean.split())
        
        intersection = words1.intersection(words2)
        union = words1.union(words2)
        
        if not union:
            return 0.0
            
        similarity = len(intersection) / len(union)
        return similarity * 100
    
    def _preprocess_text(self, text):
        """Preprocess text for basic similarity calculation"""
        if not text:
            return ""
        
        # Convert to lowercase
        text = text.lower()
        
        # Remove special characters and digits
        text = re.sub(r'[^a-zA-Z\s]', '', text)
        
        # Tokenize and remove stopwords
        words = word_tokenize(text)
        words = [word for word in words if word not in self.stop_words and len(word) > 2]
        
        return ' '.join(words)
    
    def batch_similarity(self, texts1, texts2):
        """Calculate similarity for multiple text pairs"""
        if len(texts1) != len(texts2):
            raise ValueError("Text lists must have the same length")
        
        similarities = []
        for text1, text2 in zip(texts1, texts2):
            similarity = self.calculate_similarity(text1, text2)
            similarities.append(similarity)
        
        return similarities
    
    def find_most_similar(self, query, candidates, top_k=5):
        """Find most similar candidates to query"""
        if not candidates:
            return []
        
        # Include query in texts for embedding
        all_texts = [query] + candidates
        
        try:
            embeddings = self.get_embeddings(all_texts)
            if embeddings is None:
                return []
            
            query_embedding = embeddings[0].reshape(1, -1)
            candidate_embeddings = embeddings[1:]
            
            similarities = cosine_similarity(query_embedding, candidate_embeddings)[0]
            
            # Get top-k most similar
            results = []
            for i, similarity in enumerate(similarities):
                results.append({
                    'text': candidates[i],
                    'similarity': float(similarity * 100),
                    'index': i
                })
            
            # Sort by similarity (descending)
            results.sort(key=lambda x: x['similarity'], reverse=True)
            
            return results[:top_k]
            
        except Exception as e:
            print(f"Error finding most similar: {e}")
            return []

class EnhancedSimilarityChecker:
    """Enhanced similarity checking with multiple features"""
    
    def __init__(self):
        self.similarity_model = SimilarityModel()
        self.metrics_weights = {
            'semantic_similarity': 0.6,
            'keyword_overlap': 0.2,
            'structure_similarity': 0.1,
            'length_similarity': 0.1
        }
    
    def comprehensive_evaluation(self, user_answer, correct_answer):
        """Comprehensive evaluation of answer similarity"""
        evaluation = {}
        
        # 1. Semantic similarity (main metric)
        evaluation['semantic_similarity'] = self.similarity_model.calculate_similarity(
            user_answer, correct_answer
        )
        
        # 2. Keyword overlap
        evaluation['keyword_overlap'] = self._calculate_keyword_overlap(
            user_answer, correct_answer
        )
        
        # 3. Structure similarity
        evaluation['structure_similarity'] = self._calculate_structure_similarity(
            user_answer, correct_answer
        )
        
        # 4. Length similarity
        evaluation['length_similarity'] = self._calculate_length_similarity(
            user_answer, correct_answer
        )
        
        # Calculate weighted final score
        final_score = 0
        for metric, weight in self.metrics_weights.items():
            final_score += evaluation[metric] * weight
        
        evaluation['final_score'] = final_score
        evaluation['is_correct'] = final_score >= 70
        
        return evaluation
    
    def _calculate_keyword_overlap(self, text1, text2):
        """Calculate keyword overlap between texts"""
        # Extract nouns and important words (simplified)
        words1 = set(self._extract_keywords(text1))
        words2 = set(self._extract_keywords(text2))
        
        if not words1 or not words2:
            return 0.0
        
        intersection = words1.intersection(words2)
        union = words1.union(words2)
        
        return (len(intersection) / len(union)) * 100
    
    def _extract_keywords(self, text):
        """Extract keywords from text (simplified version)"""
        if not text:
            return []
        
        # Remove common words and short words
        words = text.lower().split()
        keywords = [
            word for word in words 
            if word not in self.similarity_model.stop_words 
            and len(word) > 3
        ]
        
        return keywords[:10]  # Limit to top 10 keywords
    
    def _calculate_structure_similarity(self, text1, text2):
        """Calculate structural similarity"""
        # Count sentences (very basic structure analysis)
        sentences1 = text1.split('.')
        sentences2 = text2.split('.')
        
        # Remove empty sentences
        sentences1 = [s.strip() for s in sentences1 if s.strip()]
        sentences2 = [s.strip() for s in sentences2 if s.strip()]
        
        if not sentences1 or not sentences2:
            return 0.0
        
        # Compare number of sentences
        count1 = len(sentences1)
        count2 = len(sentences2)
        
        similarity = 1 - abs(count1 - count2) / max(count1, count2)
        return similarity * 100
    
    def _calculate_length_similarity(self, text1, text2):
        """Calculate length-based similarity"""
        len1 = len(text1.split())
        len2 = len(text2.split())
        
        if len1 == 0 or len2 == 0:
            return 0.0
        
        # Calculate length ratio (penalize extreme differences)
        ratio = min(len1, len2) / max(len1, len2)
        return ratio * 100

# Example usage
if __name__ == "__main__":
    # Test the similarity model
    model = SimilarityModel()
    
    text1 = "The capital of France is Paris"
    text2 = "Paris is the capital city of France"
    
    similarity = model.calculate_similarity(text1, text2)
    print(f"Similarity: {similarity:.2f}%")
    
    # Test enhanced checker
    enhanced = EnhancedSimilarityChecker()
    evaluation = enhanced.comprehensive_evaluation(text1, text2)
    print("Comprehensive evaluation:", evaluation)