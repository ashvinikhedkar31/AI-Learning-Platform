import React, { useState, useEffect } from "react";
import PDFUpload from "../components/pdf/PDFUpload";
import ExtractedQuestions from "../components/pdf/ExtractedQuestions";
import {
  uploadPDF,
  getUserPDFs,
  getPDFQuestions,
  deletePDF,
} from "../services/api";

const PDFManager = () => {
  const [uploadedPDFs, setUploadedPDFs] = useState([]);
  const [extractedQuestions, setExtractedQuestions] = useState({});
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");
  const [selectedPDF, setSelectedPDF] = useState(null);

  useEffect(() => {
    fetchUserPDFs();
  }, []);

  const fetchUserPDFs = async () => {
    try {
      const response = await getUserPDFs();
      setUploadedPDFs(response.data.pdfs);
    } catch (error) {
      console.error("Error fetching PDFs:", error);
      setError("Failed to load PDF documents.");
    }
  };

  const handlePDFUpload = async (file) => {
    setLoading(true);
    setError("");
    try {
      const formData = new FormData();
      formData.append("pdf", file);

      const response = await uploadPDF(formData);
      setUploadedPDFs((prev) => [response.data, ...prev]);

      const questionsResponse = await getPDFQuestions(response.data.id);
      setExtractedQuestions((prev) => ({
        ...prev,
        [response.data.id]: questionsResponse.data,
      }));

      setSelectedPDF(response.data.id);
    } catch (error) {
      console.error("Error uploading PDF:", error);
      setError("Failed to upload PDF. Please try again.");
    }
    setLoading(false);
  };

  const handlePDFSelect = async (pdfId) => {
    setSelectedPDF(pdfId);
    if (!extractedQuestions[pdfId]) {
      try {
        const questionsResponse = await getPDFQuestions(pdfId);
        setExtractedQuestions((prev) => ({
          ...prev,
          [pdfId]: questionsResponse.data,
        }));
      } catch (error) {
        console.error("Error fetching PDF questions:", error);
        setError("Failed to load questions for this PDF.");
      }
    }
  };

  const handlePDFDelete = async (pdfId) => {
    if (!window.confirm("Are you sure you want to delete this PDF?")) return;

    setLoading(true);
    setError("");

    try {
      await deletePDF(pdfId);

      setUploadedPDFs((prev) => prev.filter((pdf) => pdf.id !== pdfId));

      setExtractedQuestions((prev) => {
        const updated = { ...prev };
        delete updated[pdfId];
        return updated;
      });

      if (selectedPDF === pdfId) {
        setSelectedPDF(null);
      }
    } catch (error) {
      console.error("Error deleting PDF:", error);
      setError("Failed to delete PDF. Try again.");
    }

    setLoading(false);
  };

  return (
    <div className="pdf-manager">
      <div className="page-header">
        <h1>PDF Document Manager</h1>
        <p>Upload PDFs and extract questions automatically</p>
      </div>

      {error && <div className="error-message">{error}</div>}

      <PDFUpload onUpload={handlePDFUpload} loading={loading} />

      <div className="pdfs-section">
        <h2>Your PDF Documents</h2>

        {uploadedPDFs.length === 0 ? (
          <div className="empty-state">
            <p>No PDFs uploaded yet. Upload your first PDF to get started!</p>
          </div>
        ) : (
          <div className="pdfs-grid">
            <div className="pdfs-list">
              <h3>Uploaded Documents ({uploadedPDFs.length})</h3>

              {uploadedPDFs.map((pdf) => (
                <div
                  key={pdf.id}
                  className={`pdf-item ${
                    selectedPDF === pdf.id ? "selected" : ""
                  }`}
                >
                  <div
                    onClick={() => handlePDFSelect(pdf.id)}
                    className="pdf-content"
                  >
                    <div className="pdf-icon">📄</div>
                    <div className="pdf-info">
                      <h4>{pdf.filename}</h4>
                      <p>
                        Uploaded:{" "}
                        {new Date(pdf.upload_date).toLocaleDateString()}
                      </p>
                      <p>{pdf.general_questions_count} questions extracted</p>
                    </div>
                  </div>

                  <button
                    className="delete-btn"
                    onClick={(e) => {
                      e.stopPropagation();
                      handlePDFDelete(pdf.id);
                    }}
                  >
                    ❌ Delete
                  </button>
                </div>
              ))}
            </div>

            <div className="pdf-details">
              {selectedPDF ? (
                <div className="pdf-questions">
                  <h3>Extracted Questions</h3>
                  {extractedQuestions[selectedPDF] ? (
                    <ExtractedQuestions
                      questions={extractedQuestions[selectedPDF]}
                      pdfId={selectedPDF}
                    />
                  ) : (
                    <div className="loading">Loading questions...</div>
                  )}
                </div>
              ) : (
                <div className="no-selection">
                  <p>Select a PDF to view extracted questions</p>
                </div>
              )}
            </div>
          </div>
        )}
      </div>
    </div>
  );
};

export default PDFManager;
