import re
import random
from transformers import pipeline, AutoTokenizer, AutoModelForCausalLM
import torch
from typing import List, Dict, Any

class QuestionGenerator:
    def __init__(self):
        self.qa_pipeline = None
        self.generator_pipeline = None
        self.load_models()
    
    def load_models(self):
        """Load the necessary models for question generation"""
        try:
            # Load QA model for answer extraction
            self.qa_pipeline = pipeline(
                "question-answering",
                model="distilbert-base-cased-distilled-squad"
            )
            
            # Load text generation model for question generation
            try:
                self.generator_pipeline = pipeline(
                    "text-generation",
                    model="gpt2",
                    tokenizer="gpt2",
                    max_length=100,
                    truncation=True
                )
            except:
                print("GPT-2 model not available, using fallback methods")
                self.generator_pipeline = None
                
            print("Question generator models loaded successfully")
            
        except Exception as e:
            print(f"Error loading models: {e}")
            self.qa_pipeline = pipeline("question-answering")
    
    def generate_from_text(self, text: str, num_questions: int = 5) -> List[Dict[str, Any]]:
        """Generate questions from given text"""
        if not text:
            return []
        
        questions = []
        
        # Method 1: Extract key sentences and convert to questions
        key_sentences = self._extract_key_sentences(text, num_questions * 2)
        
        for sentence in key_sentences[:num_questions]:
            question = self._sentence_to_question(sentence)
            if question:
                questions.append({
                    'question': question,
                    'context': sentence,
                    'type': 'generated',
                    'confidence': 0.8
                })
        
        # Method 2: Use pattern-based generation
        if len(questions) < num_questions:
            pattern_questions = self._pattern_based_generation(text, num_questions - len(questions))
            questions.extend(pattern_questions)
        
        # Method 3: Use AI generation if available
        if len(questions) < num_questions and self.generator_pipeline:
            try:
                ai_questions = self._ai_generated_questions(text, num_questions - len(questions))
                questions.extend(ai_questions)
            except Exception as e:
                print(f"AI question generation failed: {e}")
        
        return questions[:num_questions]
    
    def _extract_key_sentences(self, text: str, max_sentences: int) -> List[str]:
        """Extract key sentences from text"""
        # Split into sentences
        sentences = re.split(r'[.!?]+', text)
        sentences = [s.strip() for s in sentences if s.strip()]
        
        # Filter sentences by length and content
        key_sentences = []
        for sentence in sentences:
            if self._is_potential_question_sentence(sentence):
                key_sentences.append(sentence)
        
        # Return most important sentences (simplified - just take first few)
        return key_sentences[:max_sentences]
    
    def _is_potential_question_sentence(self, sentence: str) -> bool:
        """Check if a sentence can be converted to a question"""
        # Basic checks
        if len(sentence.split()) < 5 or len(sentence.split()) > 25:
            return False
        
        # Check for important keywords (simplified)
        important_keywords = ['is', 'are', 'was', 'were', 'has', 'have', 'can', 'could', 'will', 'would']
        if any(keyword in sentence.lower().split() for keyword in important_keywords):
            return True
        
        return False
    
    def _sentence_to_question(self, sentence: str) -> str:
        """Convert a statement sentence to a question"""
        words = sentence.split()
        
        if len(words) < 3:
            return ""
        
        # Simple transformation rules
        lower_sentence = sentence.lower()
        
        # Rule 1: "X is Y" -> "What is X?" or "Who is X?"
        if lower_sentence.startswith(('the ', 'a ', 'an ')):
            # Remove article and find the subject
            subject_end = sentence.find(' is ')
            if subject_end > 0:
                subject = sentence[:subject_end].strip()
                # Remove articles
                subject = re.sub(r'^(The |the |A |a |An |an )', '', subject)
                return f"What is {subject}?"
        
        # Rule 2: "X can Y" -> "What can X do?"
        if ' can ' in lower_sentence:
            parts = sentence.split(' can ', 1)
            if len(parts) == 2:
                subject = parts[0].strip()
                action = parts[1].strip()
                return f"What can {subject} do?"
        
        # Rule 3: "X has Y" -> "What does X have?"
        if ' has ' in lower_sentence:
            parts = sentence.split(' has ', 1)
            if len(parts) == 2:
                subject = parts[0].strip()
                return f"What does {subject} have?"
        
        # Fallback: Use the first few words to form a basic question
        if len(words) > 4:
            return f"What is {words[0]} {words[1]}?"
        else:
            return f"What is {words[0]}?"
    
    def _pattern_based_generation(self, text: str, num_questions: int) -> List[Dict[str, Any]]:
        """Generate questions using pattern-based approach"""
        questions = []
        
        # Extract named entities and key terms
        key_terms = self._extract_key_terms(text)
        
        # Generate questions based on patterns
        patterns = [
            "What is {term}?",
            "How does {term} work?",
            "Why is {term} important?",
            "When was {term} discovered?",
            "Who discovered {term}?",
            "Where is {term} located?",
            "What are the benefits of {term}?",
            "How is {term} used?"
        ]
        
        for term in key_terms[:num_questions]:
            pattern = random.choice(patterns)
            question = pattern.format(term=term)
            
            questions.append({
                'question': question,
                'context': f"Information about {term}",
                'type': 'pattern_based',
                'confidence': 0.6
            })
        
        return questions[:num_questions]
    
    def _extract_key_terms(self, text: str) -> List[str]:
        """Extract key terms from text (simplified)"""
        # Simple approach: extract capitalized words and longer nouns
        words = text.split()
        key_terms = []
        
        for word in words:
            # Remove punctuation
            clean_word = re.sub(r'[^\w\s]', '', word)
            
            # Check if it's a potential key term
            if (clean_word.istitle() and len(clean_word) > 3) or len(clean_word) > 6:
                key_terms.append(clean_word)
        
        # Remove duplicates and return
        return list(set(key_terms))[:10]
    
    def _ai_generated_questions(self, text: str, num_questions: int) -> List[Dict[str, Any]]:
        """Generate questions using AI model"""
        if not self.generator_pipeline:
            return []
        
        try:
            # Create prompt for question generation
            prompt = f"""
            Based on the following text, generate {num_questions} relevant questions:
            
            Text: {text[:500]}  # Limit text length
            
            Questions:
            1."""
            
            # Generate questions
            response = self.generator_pipeline(
                prompt,
                max_length=200,
                num_return_sequences=1,
                temperature=0.7,
                do_sample=True
            )
            
            generated_text = response[0]['generated_text']
            
            # Extract questions from generated text
            questions = []
            lines = generated_text.split('\n')
            
            for line in lines:
                line = line.strip()
                if line and any(line.startswith(str(i)) for i in range(1, 10)):
                    # Remove numbering
                    question_text = re.sub(r'^\d+\.\s*', '', line)
                    if question_text.endswith('?'):
                        questions.append({
                            'question': question_text,
                            'context': text[:100] + '...',
                            'type': 'ai_generated',
                            'confidence': 0.9
                        })
            
            return questions[:num_questions]
            
        except Exception as e:
            print(f"AI generation error: {e}")
            return []
    
    def generate_multiple_choice(self, question: str, correct_answer: str, num_options: int = 4) -> Dict[str, Any]:
        """Generate multiple choice options for a question"""
        if num_options < 2:
            num_options = 4
        
        # Generate distractors (wrong answers)
        distractors = self._generate_distractors(correct_answer, num_options - 1)
        
        # Combine correct answer and distractors
        all_options = [correct_answer] + distractors
        
        # Shuffle options
        random.shuffle(all_options)
        
        # Find the index of correct answer
        correct_index = all_options.index(correct_answer)
        
        return {
            'question': question,
            'options': all_options,
            'correct_index': correct_index,
            'correct_answer': correct_answer
        }
    
    def _generate_distractors(self, correct_answer: str, num_distractors: int) -> List[str]:
        """Generate plausible wrong answers"""
        distractors = []
        
        # Simple distractor generation based on answer type
        lower_answer = correct_answer.lower()
        
        # Type-based distractors
        if any(word in lower_answer for word in ['paris', 'london', 'berlin', 'rome']):
            # Capital cities
            cities = ['Tokyo', 'Madrid', 'Moscow', 'Beijing', 'Cairo', 'Delhi']
            distractors = random.sample([c for c in cities if c != correct_answer], num_distractors)
        
        elif any(word in lower_answer for word in ['yes', 'no', 'true', 'false']):
            # Boolean type
            options = ['True', 'False', 'Yes', 'No', 'Maybe', 'Sometimes']
            distractors = random.sample([o for o in options if o != correct_answer], num_distractors)
        
        elif any(word in lower_answer for word in ['water', 'liquid', 'solid', 'gas']):
            # Science concepts
            science_terms = ['Oxygen', 'Hydrogen', 'Nitrogen', 'Carbon', 'Gold', 'Silver']
            distractors = random.sample(science_terms, num_distractors)
        
        else:
            # Generic distractors
            generic = ['Maybe', 'Sometimes', 'Rarely', 'Often', 'Never', 'Always']
            distractors = random.sample(generic, min(num_distractors, len(generic)))
        
        return distractors

# Example usage
if __name__ == "__main__":
    generator = QuestionGenerator()
    
    sample_text = """
    The Renaissance was a period in European history marking the transition from the Middle Ages to modernity. 
    It occurred between the 14th and 17th centuries, promoting the rediscovery of classical philosophy, 
    literature, and art. Some of the greatest thinkers, authors, statesmen, scientists, and artists in 
    human history thrived during this era, while global exploration opened new lands and cultures to European commerce.
    """
    
    questions = generator.generate_from_text(sample_text, 3)
    print("Generated Questions:")
    for i, q in enumerate(questions, 1):
        print(f"{i}. {q['question']} (Type: {q['type']}, Confidence: {q['confidence']})")
    
    # Generate multiple choice for first question
    if questions:
        mcq = generator.generate_multiple_choice(
            questions[0]['question'], 
            "A period in European history", 
            4
        )
        print("\nMultiple Choice Question:")
        print(f"Q: {mcq['question']}")
        for j, option in enumerate(mcq['options']):
            marker = "✓" if j == mcq['correct_index'] else " "
            print(f"  {marker} {chr(65+j)}. {option}")