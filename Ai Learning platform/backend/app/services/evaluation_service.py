class EvaluationService:
    def __init__(self):
        self.metrics = {}
    
    def calculate_comprehensive_score(self, user_answer, correct_answer, question_context=None):
        """Calculate a comprehensive evaluation score using multiple metrics"""
        
        # Word-based similarity
        word_similarity = self._calculate_word_similarity(user_answer, correct_answer)
        
        # Semantic similarity
        semantic_similarity = self._calculate_semantic_similarity(user_answer, correct_answer)
        
        # Structure analysis
        structure_score = self._analyze_structure(user_answer, correct_answer)
        
        # Content coverage
        content_coverage = self._calculate_content_coverage(user_answer, correct_answer)
        
        # Combined score (weighted average)
        final_score = (
            word_similarity * 0.25 +
            semantic_similarity * 0.35 +
            structure_score * 0.20 +
            content_coverage * 0.20
        )
        
        return {
            'final_score': final_score * 100,
            'breakdown': {
                'word_similarity': word_similarity * 100,
                'semantic_similarity': semantic_similarity * 100,
                'structure_score': structure_score * 100,
                'content_coverage': content_coverage * 100
            }
        }
    
    def _calculate_word_similarity(self, text1, text2):
        words1 = set(text1.lower().split())
        words2 = set(text2.lower().split())
        
        if not words1 or not words2:
            return 0.0
        
        intersection = words1.intersection(words2)
        union = words1.union(words2)
        
        return len(intersection) / len(union)
    
    def _calculate_semantic_similarity(self, text1, text2):
        # Placeholder for semantic similarity calculation
        # In practice, use sentence transformers or similar
        return self._calculate_word_similarity(text1, text2) * 0.8
    
    def _analyze_structure(self, user_answer, correct_answer):
        user_sentences = user_answer.split('.')
        correct_sentences = correct_answer.split('.')
        
        user_count = len([s for s in user_sentences if len(s.strip()) > 10])
        correct_count = len([s for s in correct_sentences if len(s.strip()) > 10])
        
        if correct_count == 0:
            return 0.0
        
        ratio = min(user_count / correct_count, 1.5)
        return ratio / 1.5
    
    def _calculate_content_coverage(self, user_answer, correct_answer):
        # Simple content coverage based on key phrases
        key_phrases = self._extract_key_phrases(correct_answer)
        if not key_phrases:
            return 0.0
        
        covered = 0
        for phrase in key_phrases:
            if phrase.lower() in user_answer.lower():
                covered += 1
        
        return covered / len(key_phrases)
    
    def _extract_key_phrases(self, text):
        # Simple key phrase extraction (in practice, use NLP)
        sentences = text.split('.')
        phrases = []
        for sentence in sentences:
            words = sentence.strip().split()
            if len(words) >= 3 and len(words) <= 8:
                phrases.append(' '.join(words))
        return phrases[:5]  # Return top 5 phrases