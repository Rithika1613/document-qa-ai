# Industry-Oriented Document Question Answering System Using Generative AI

## Overview

The Industry-Oriented Document Question Answering System is a Generative AI application that allows users to upload PDF documents and ask questions related to their content. The system extracts information from the uploaded document, performs semantic search using vector embeddings, and generates accurate answers based on the document content.

This project demonstrates the practical implementation of Retrieval-Augmented Generation (RAG), Natural Language Processing (NLP), Vector Databases, and Generative AI.

---

## Features

* Upload PDF documents
* Extract text from PDF files
* Split documents into smaller chunks
* Generate vector embeddings
* Store embeddings using FAISS
* Perform semantic similarity search
* Answer user questions based on document content
* Local AI model support (FLAN-T5)
* No paid API required

---

## Technologies Used

* Python
* Flask
* LangChain
* FAISS
* PyPDF
* Sentence Transformers
* Hugging Face Transformers
* FLAN-T5
* HTML
* JavaScript
* Bootstrap

---

## Project Architecture

User
→ Upload PDF
→ Text Extraction
→ Text Chunking
→ Embedding Generation
→ FAISS Vector Database
→ User Question
→ Similarity Search
→ Relevant Chunks Retrieved
→ FLAN-T5 Model
→ Generated Answer

---

## Installation

### Clone the Repository

```bash
git clone https://github.com/your-username/document-qa-system.git
cd document-qa-system
```

### Create Virtual Environment

```bash
python -m venv venv
```

### Activate Virtual Environment

Windows:

```bash
venv\Scripts\activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Run the Application

```bash
python app.py
```

Open your browser and visit:

```text
http://127.0.0.1:5000
```

---

## Project Structure

```text
Document-QA-System/
│
├── app.py
├── requirements.txt
├── uploads/
├── faiss_index/
│
├── templates/
│   └── index.html
│
├── static/
│
└── README.md
```

---

## Workflow

1. User uploads a PDF document.
2. Text is extracted from the PDF.
3. Text is divided into smaller chunks.
4. Embeddings are generated using Sentence Transformers.
5. Embeddings are stored in a FAISS vector database.
6. User asks a question.
7. Relevant chunks are retrieved using semantic search.
8. FLAN-T5 generates an answer based on the retrieved content.
9. The answer is displayed to the user.

---

## Example Questions

* How many paid leaves are provided?
* What are the office working hours?
* What is the remote work policy?
* Who should employees contact for HR-related issues?

---

## Future Enhancements

* Support multiple document uploads
* Chat history functionality
* User authentication
* Cloud deployment
* Support for DOCX and TXT files
* Advanced LLM integration

---

## Author

Project developed as part of a Generative AI and Document Intelligence academic project.

---

## License

This project is intended for educational and learning purposes.
