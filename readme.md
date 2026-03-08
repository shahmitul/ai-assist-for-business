<h1 align="center">🤖 Owner Assist AI: Multi-Tenant RAG Platform</h1>

<p align="center">
<b>AI-powered document chat and retrieval for every user, with secure, isolated storage and flexible LLM backends (Gemini, Ollama).</b>
</p>

---

## What is Owner Assist AI?

Owner Assist AI is a modern, multi-tenant Retrieval-Augmented Generation (RAG) API platform built with FastAPI. It enables users to upload documents (PDF, CSV, XLSX), automatically chunk and embed them, and then chat with their own data using advanced Large Language Models (LLMs) like Google Gemini or local Ollama models. Each user's data is securely isolated using JWT-based namespaces and stored in Pinecone vector DB.

### Why AI? Why RAG?

Traditional chatbots and LLMs can only answer questions based on their training data. **RAG (Retrieval-Augmented Generation)** combines the power of LLMs with your own documents, enabling:

- **Context-aware answers:** The AI retrieves relevant document chunks before generating a response, so answers are grounded in your data.
- **Transparency:** Sources for each answer are returned, so you know where information comes from.
- **Multi-tenancy:** Each user's data is isolated, making it safe for SaaS and enterprise use.
- **Flexible AI backend:** Use Gemini for production, Ollama for local/dev, or extend to other LLMs easily.

---

## Features

- **Multi-Tenant Isolation:** Each user's data is isolated using JWT-based namespaces.
- **Document Upload:** Supports PDF, CSV, and XLSX uploads; automatic text extraction and chunking.
- **AI Chat:** Query your uploaded documents using LLMs (Gemini or Ollama).
- **Vector Storage:** Embeddings stored in Pinecone, with local and cloud support.
- **Webhook Integration:** Example WhatsApp webhook endpoint for extensibility.
- **Environment-based LLM Switching:** Use Gemini in production, Ollama locally.

---

## Project Structure

```
app/
	main.py                # FastAPI app factory
	core/
		config.py            # Settings and environment variables
		security.py          # JWT authentication and user isolation
	api/v1/
		api.py               # API router
		endpoints/
			upload.py          # Document upload & processing
			chat.py            # AI chat endpoint
			webhook.py         # Webhook example (WhatsApp)
	services/
		ai_service.py        # LLM abstraction (Gemini/Ollama)
		storage_service.py   # Pinecone vector storage logic
requirements.in
requirements.txt
.env                     # Environment variables (not committed)
```

---

## Getting Started

1. **Clone the repository:**
	 ```sh
	 git clone https://github.com/shahmitul/owner-assist.git
	 cd owner-assist
	 ```

2. **Install dependencies:**
	 ```sh
	 python3.10 -m venv venv
	 source venv/bin/activate
	 pip install -r requirements.txt
	 ```

3. **Configure environment variables:**
	 - Copy `.env.example` to `.env` and fill in your keys:
		 ```
		 PROJECT_NAME="Owner Assist AI"
		 GEMINI_API_KEY="your_actual_gemini_key_here"
		 PINECONE_API_KEY="your_actual_pinecone_key_here"
		 PINECONE_INDEX_NAME="business-vault"
		 ```

4. **Run the app:**
	 ```sh
	 uvicorn app.main:app --reload
	 ```

---

## API Endpoints

- **POST `/api/v1/documents/process`**  
	Upload and index a document (PDF, CSV, XLSX).

- **POST `/api/v1/chat/query`**  
	Query your uploaded documents using natural language.

- **GET `/api/v1/webhook/whatsapp`**  
	WhatsApp webhook verification (example).

- **POST `/api/v1/webhook/whatsapp`**  
	WhatsApp webhook receiver (example).

All endpoints require JWT authentication. For development, you can use a mock token like `test-agent-123` as the `Authorization: Bearer` header.

---

## Authentication

- Uses JWT tokens for user/tenant isolation.
- In development, sending a token starting with `test-agent` will bypass real JWT validation and use the token as the user ID.

---

## Environment Variables

- `PROJECT_NAME` – Name of the project.
- `GEMINI_API_KEY` – API key for Google Gemini (production).
- `PINECONE_API_KEY` – Pinecone API key.
- `PINECONE_INDEX_NAME` – Pinecone index name.
- `ENVIRONMENT` – Set to `development` for local Ollama, `production` for Gemini.

---

## Dependencies

See `requirements.in` and `requirements.txt` for all dependencies. Key libraries:
- FastAPI, Uvicorn
- Pinecone
- LangChain, Ollama, Google Generative AI
- PyJWT, python-jose
- pandas, openpyxl, pypdf

---

## Development Notes

- Local development uses Ollama and a local Pinecone Docker container.
- Production uses Gemini and Pinecone cloud.
- Extend endpoints or add new LLM providers via the `ai_service.py` abstraction.

---

## License

MIT License

