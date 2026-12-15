 Personal Study Coach – AI-Powered RAG Study Assistant

An AI-powered learning assistant that helps students understand their study materials using Retrieval-Augmented Generation (RAG).

Upload a PDF, ask questions about its content, and generate easy-to-understand summaries with the help of AI.

🚀 Features

📄 PDF Upload: Upload your study materials in PDF format.

💬 Ask Questions: Ask questions based on your uploaded PDF.

🤖 AI-Powered Answers: Get simple explanations using Gemini AI.

📖 Document Summarization: Generate summaries of your study materials.

🔍 Semantic Search: Retrieve relevant information using vector embeddings.

📚 Personal Learning Assistant: Learn from your own notes.

🛠️ Technologies Used

Python

Streamlit

Google Gemini API

Retrieval-Augmented Generation (RAG)

Sentence Transformers / Embeddings

ChromaDB

PyPDF

🏗️ Project Architecture

User uploads a PDF.

PDF text is extracted.

Extracted text is divided into smaller chunks.

Chunks are converted into vector embeddings.

Embeddings are stored in a vector database.

User asks a question.

Relevant chunks are retrieved.

Gemini AI generates an answer using the retrieved context.

📂 Project Structure

personal-study-coach/
│
├── app.py
├── embeddings.py
├── pdf_reader.py
├── text_chunker.py
├── vector_store.py
├── rag_pipeline.py
├── quiz_generator.py
├── requirements.txt
├── .gitignore
└── README.md

⚙️ Installation and Setup

1. Clone the repository

git clone https://github.com/anshtiwari300708-lab/personal-study-coach.git

2. Open the project folder

cd personal-study-coach

3. Install dependencies

pip install -r requirements.txt

4. Configure Gemini API Key

Create a .env file in the project folder:

GEMINI_API_KEY=your_gemini_api_key

Replace the placeholder with your own API key. Never upload your .env file to GitHub.

5. Run the application

streamlit run app.py

🎯 Project Goal

The goal of this project is to make learning easier and smarter by using Artificial Intelligence. Students can interact with their own study materials instead of manually searching through lengthy PDFs.

👨‍💻 Developer

Ansh Tiwari

B.Tech – Artificial Intelligence and Machine Learning

GitHub: https://github.com/anshtiwari300708-lab

⭐ If you find this project useful, consider giving it a star!
