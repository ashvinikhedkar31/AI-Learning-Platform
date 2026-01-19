import React, { useState } from "react";
import QuestionInput from "../components/questions/QuestionInput";
import AnswerInput from "../components/questions/AnswerInput";
import AIResponse from "../components/questions/AIResponse";
import { askQuestion, evaluateAnswer } from "../services/api";

const AskAI = () => {
  const [question, setQuestion] = useState("");
  const [userAnswer, setUserAnswer] = useState("");
  const [aiResponse, setAiResponse] = useState(null);
  const [evaluation, setEvaluation] = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");

  const handleAskQuestion = async () => {
    if (!question.trim()) return;

    setLoading(true);
    setError("");
    try {
      const response = await askQuestion({ question });
      setAiResponse(response.data);
      setEvaluation(null);
    } catch (error) {
      console.error("Error asking question:", error);
      setError("Failed to get AI response. Please try again.");
    }
    setLoading(false);
  };

  const handleEvaluateAnswer = async () => {
    if (!aiResponse || !userAnswer.trim()) return;

    setLoading(true);
    setError("");
    try {
      const evalData = {
        question_id: aiResponse.question_id,
        user_answer: userAnswer,
        correct_answer: aiResponse.ai_answer,
        question: question,
      };

      const response = await evaluateAnswer(evalData);
      setEvaluation(response.data);
    } catch (error) {
      console.error("Error evaluating answer:", error);
      setError("Failed to evaluate answer. Please try again.");
    }
    setLoading(false);
  };

  const resetForm = () => {
    setQuestion("");
    setUserAnswer("");
    setAiResponse(null);
    setEvaluation(null);
    setError("");
  };

  return (
    <div className="ask-ai-page">
      <div className="page-header">
        <h1>Ask AI Questions</h1>
        <p>Get AI-generated answers and evaluate your responses</p>
      </div>

      {error && <div className="error-message">{error}</div>}

      <QuestionInput
        question={question}
        setQuestion={setQuestion}
        onAsk={handleAskQuestion}
        loading={loading}
      />

      {aiResponse && <AIResponse response={aiResponse} />}

      {aiResponse && (
        <AnswerInput
          userAnswer={userAnswer}
          setUserAnswer={setUserAnswer}
          onEvaluate={handleEvaluateAnswer}
          loading={loading}
        />
      )}

      {evaluation && (
        <div className="evaluation-result">
          <h3>Evaluation Result</h3>
          <div
            className={`score ${
              evaluation.evaluation.is_correct ? "correct" : "incorrect"
            }`}
          >
            Accuracy: {evaluation.evaluation.accuracy_percentage?.toFixed(2)}%
          </div>
          <div className="feedback">
            <strong>Feedback:</strong> {evaluation.evaluation.feedback}
          </div>
          <div className="improvements">
            <strong>Suggestions:</strong> {evaluation.evaluation.improvements}
          </div>
          {evaluation.detailed_analysis && (
            <div className="detailed-analysis">
              <strong>Detailed Analysis:</strong>
              <ul>
                <li>
                  User answer length:{" "}
                  {evaluation.detailed_analysis.user_answer_length} words
                </li>
                <li>
                  Word overlap:{" "}
                  {evaluation.detailed_analysis.word_overlap_percentage?.toFixed(
                    1
                  )}
                  %
                </li>
                <li>
                  Key concepts matched:{" "}
                  {evaluation.detailed_analysis.key_concepts_matched?.join(
                    ", "
                  ) || "None"}
                </li>
              </ul>
            </div>
          )}
        </div>
      )}

      {(aiResponse || evaluation) && (
        <div className="action-buttons">
          <button onClick={resetForm} className="btn btn-secondary">
            Ask New Question
          </button>
        </div>
      )}
    </div>
  );
};

export default AskAI;
