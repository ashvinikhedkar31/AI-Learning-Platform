import torch
from transformers import pipeline, AutoTokenizer, AutoModel
from sklearn.metrics.pairwise import cosine_similarity


class AIModelService:
    def __init__(self):
        print("Loading AI models...")

        # ✅ Question Answering model
        self.qa_pipeline = pipeline(
            "question-answering",
            model="distilbert-base-cased-distilled-squad"
        )

        # ✅ Text Generation model (for open questions)
        self.generator = pipeline(
            "text-generation",
            model="distilgpt2"
        )

        # ✅ Similarity model
        self.tokenizer = AutoTokenizer.from_pretrained(
            "sentence-transformers/all-MiniLM-L6-v2"
        )
        self.similarity_model = AutoModel.from_pretrained(
            "sentence-transformers/all-MiniLM-L6-v2"
        )

        print("Models loaded successfully ✅")

    # ---------------------------------------------------
    # 🔹 Embedding for similarity
    # ---------------------------------------------------
    def get_embedding(self, text):
        if not text:
            return None

        try:
            inputs = self.tokenizer(
                text,
                return_tensors="pt",
                truncation=True,
                padding=True,
                max_length=256
            )
            with torch.no_grad():
                outputs = self.similarity_model(**inputs)

            return outputs.last_hidden_state.mean(dim=1).numpy()

        except Exception as e:
            print("Embedding error:", e)
            return None

    # ---------------------------------------------------
    # 🔹 Similarity calculation
    # ---------------------------------------------------
    def calculate_similarity(self, text1, text2):
        if not text1 or not text2:
            return 0.0

        emb1 = self.get_embedding(text1)
        emb2 = self.get_embedding(text2)

        if emb1 is not None and emb2 is not None:
            similarity = cosine_similarity(emb1, emb2)[0][0]
            return float(similarity * 100)

        return 0.0

    # ---------------------------------------------------
    # 🔹 Generate AI Answer
    # ---------------------------------------------------
    def generate_answer(self, question, context=None):
        if not question:
            return "Please provide a question."

        try:
            # ✅ If context exists → QA model
            if context:
                result = self.qa_pipeline(
                    question=question,
                    context=context[:1000]
                )
                return result["answer"]

            # ✅ If no context → text generation model
            prompt = f"Question: {question}\nAnswer:"
            output = self.generator(
                prompt,
                max_length=120,
                num_return_sequences=1,
                temperature=0.7
            )

            answer = output[0]["generated_text"]
            answer = answer.replace(prompt, "").strip()

            return answer if answer else "I could not generate a proper answer."

        except Exception as e:
            print("AI generation error:", e)
            return "AI failed to generate answer."

    # ---------------------------------------------------
    # 🔹 Evaluate Answer (FIXED)
    # ---------------------------------------------------
    def evaluate_answer(self, user_answer, correct_answer, *args, **kwargs):
        if not user_answer or not correct_answer:
            return {
                "similarity_score": 0.0,
                "accuracy_percentage": 0.0,
                "is_correct": False,
                "feedback": "Please provide both answers.",
                "improvements": "Try answering with more details."
            }

        similarity = self.calculate_similarity(user_answer, correct_answer)
        is_correct = similarity >= 70

        return {
            "similarity_score": similarity,
            "accuracy_percentage": similarity,
            "is_correct": is_correct,
            "feedback": self._generate_feedback(similarity),
            "improvements": "Try to include more relevant keywords."
        }

    # ---------------------------------------------------
    # 🔹 Feedback generator
    # ---------------------------------------------------
    def _generate_feedback(self, score):
        if score >= 90:
            return "🎉 Excellent answer!"
        elif score >= 75:
            return "✅ Good answer."
        elif score >= 60:
            return "⚠️ Needs improvement."
        else:
            return "❌ Incorrect answer."
