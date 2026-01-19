import React, { useState } from "react";

const PDFUpload = ({ onUpload, loading }) => {
  const [selectedFile, setSelectedFile] = useState(null);
  const [dragActive, setDragActive] = useState(false);

  const handleFileChange = (e) => {
    const file = e.target.files[0];
    if (file && file.type === "application/pdf") {
      setSelectedFile(file);
    } else {
      alert("Please select a PDF file");
    }
  };

  const handleDrag = (e) => {
    e.preventDefault();
    e.stopPropagation();
    if (e.type === "dragenter" || e.type === "dragover") {
      setDragActive(true);
    } else if (e.type === "dragleave") {
      setDragActive(false);
    }
  };

  const handleDrop = (e) => {
    e.preventDefault();
    e.stopPropagation();
    setDragActive(false);

    const file = e.dataTransfer.files[0];
    if (file && file.type === "application/pdf") {
      setSelectedFile(file);
    } else {
      alert("Please drop a PDF file");
    }
  };

  const handleUpload = () => {
    if (selectedFile) {
      onUpload(selectedFile);
      setSelectedFile(null);
    }
  };

  return (
    <div className="card">
      <div className="card-header">
        <h2>Upload PDF Document</h2>
      </div>

      <div
        className={`upload-area ${dragActive ? "drag-active" : ""}`}
        onDragEnter={handleDrag}
        onDragLeave={handleDrag}
        onDragOver={handleDrag}
        onDrop={handleDrop}
      >
        <div className="upload-content">
          <div className="upload-icon">📄</div>
          <p>Drag and drop your PDF file here, or click to browse</p>
          <input
            type="file"
            accept=".pdf"
            onChange={handleFileChange}
            className="file-input"
            id="pdf-upload"
          />
          <label htmlFor="pdf-upload" className="btn btn-secondary">
            Browse Files
          </label>
        </div>
      </div>

      {selectedFile && (
        <div className="selected-file">
          <p>
            <strong>Selected file:</strong> {selectedFile.name}
          </p>
          <button
            onClick={handleUpload}
            className="btn btn-primary"
            disabled={loading}
          >
            {loading ? "Processing..." : "Upload & Extract Questions"}
          </button>
        </div>
      )}
    </div>
  );
};

export default PDFUpload;
