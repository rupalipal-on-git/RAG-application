# Logistics Document Intelligence using Retrieval-Augmented Generation (RAG)

## Project Overview

The Logistics Document Intelligence Application is an AI-powered web application that allows users to upload logistics-related documents, such as PDF reports and manuals, and interact with their content through a chatbot.

The application uses Retrieval-Augmented Generation (RAG) to retrieve relevant information from uploaded documents and generate context-aware answers to user queries.

## Key Features

- **PDF Document Upload:** Upload logistics-related PDF documents.
- **Document Processing:** Extracts and processes text from uploaded documents.
- **Text Chunking:** Splits documents into smaller chunks for efficient retrieval.
- **Vector Embeddings:** Converts text chunks into numerical representations.
- **Vector Database:** Uses FAISS for storing and retrieving relevant document embeddings.
- **AI-Powered Chatbot:** Allows users to ask questions about uploaded documents.
- **Context-Aware Responses:** Generates answers based on retrieved document content.

## Technologies Used

- Python
- Flask
- LangChain
- Retrieval-Augmented Generation (RAG)
- FAISS Vector Database
- Hugging Face / OpenAI Embeddings (depending on configured provider)
- Large Language Models (LLMs)
- PyPDF
- HTML and CSS

## Application Workflow

1. User uploads a logistics PDF document through the Flask web interface.
2. The application extracts text from the uploaded document.
3. Extracted text is divided into smaller chunks.
4. Embeddings are generated for the document chunks.
5. FAISS stores the embeddings in a vector database.
6. User submits a question through the chatbot.
7. The retriever finds relevant document chunks.
8. The LLM generates an answer using the retrieved context.

## Project Structure

```text
Logistics-RAG-Application/
│
├── app.py
├── rag_pipeline.py
├── templates/
│   └── index.html
├── requirements.txt
└── README.md
```

## Installation and Setup

1. Clone the repository:

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

2. Navigate to the project directory:

```bash
cd Logistics-RAG-Application
```

3. Create and activate your Python environment.

4. Install dependencies:

```bash
pip install -r requirements.txt
```

5. Configure the required API keys and environment variables, if applicable, in a local `.env` file.

6. Run the Flask application:

```bash
python app.py
```

7. Open your browser:

```text
http://127.0.0.1:5000/
```

## Project Objective

To simplify logistics document analysis by combining document retrieval techniques with Generative AI, enabling users to obtain relevant information from their logistics documents through natural-language queries.

## Future Enhancements

- Support for multiple document formats.
- Improved document retrieval accuracy.
- Conversation history.
- Deployment as a publicly accessible web application.
