# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

Chat with My Emails - A RAG-powered chatbot for conversing with your Gmail emails. Built with FastAPI backend, Vue.js 3 frontend, PostgreSQL with pgvector for embeddings, and OpenAI for LLM/embeddings.

## Development Commands

### Backend (FastAPI)
- **Install dependencies**: `pip install -r backend/requirements.txt`
- **Run development server**: `cd backend && uvicorn app.main:app --reload`
- **Database migrations**: `cd backend && alembic upgrade head`
- **Create migration**: `cd backend && alembic revision --autogenerate -m "description"`
- **Run Celery worker**: `cd backend && celery -A app.core.celery worker --loglevel=info`

### Frontend (Vue.js 3)
- **Install dependencies**: `cd frontend && npm install`
- **Run development server**: `cd frontend && npm run dev`
- **Build for production**: `cd frontend && npm run build`
- **Lint code**: `cd frontend && npm run lint`

### Docker
- **Start all services**: `docker-compose up -d`
- **View logs**: `docker-compose logs -f [service_name]`
- **Rebuild services**: `docker-compose up --build`

## Architecture

### Backend Structure
- **app/api/v1/**: REST API endpoints
- **app/core/**: Configuration, security, database setup
- **app/db/models/**: SQLAlchemy models (User, Email, EmailChunk, etc.)
- **app/services/**: Business logic (Gmail sync, embeddings, RAG, chat)
- **app/utils/**: Utility functions

### Key Models
- **User**: User authentication via Google OAuth
- **EmailAccount**: Gmail account connection with tokens
- **Email**: Email metadata and content
- **EmailChunk**: Text chunks with embeddings for RAG
- **Conversation/ChatMessage**: Chat history

### Data Flow
1. **Gmail Sync**: Gmail API → Email extraction → Text chunking → OpenAI embeddings → PostgreSQL
2. **Chat Query**: User question → Embedding → Vector search → Context retrieval → OpenAI → Response

### Tech Stack
- **Backend**: FastAPI, SQLAlchemy, pgvector, Celery, OpenAI
- **Frontend**: Vue 3, Pinia, Tailwind CSS, Axios
- **Database**: PostgreSQL with pgvector extension
- **Services**: Redis (Celery), Google Gmail API

## Environment Setup

1. Copy `backend/.env.example` to `backend/.env` and configure:
   - Database URL
   - Google OAuth credentials
   - OpenAI API key
   - Secret keys

2. Start PostgreSQL with pgvector extension
3. Run database migrations
4. Start Redis for Celery tasks
5. Configure Google OAuth app with correct redirect URI

## Key Features to Implement

- Google OAuth authentication
- Gmail email synchronization
- Text chunking and embedding generation
- Vector similarity search
- RAG-based chat responses
- Conversation history
- Real-time email processing with Celery