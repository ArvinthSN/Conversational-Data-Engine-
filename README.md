# Talk To Database Engine 🚀

> AI-Powered Natural Language to SQL Database Engine with Voice Assistant

A complete full-stack application that enables you to interact with PostgreSQL databases using natural language queries, powered by Google Gemini AI, with support for semantic search, data ingestion, and voice commands.

![version](https://img.shields.io/badge/version-1.0.0-blue)
![React](https://img.shields.io/badge/React-18.2.0-61dafb)
![FastAPI](https://img.shields.io/badge/FastAPI-0.109.0-009688)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-12+-336791)

## 🌟 Features

- **🤖 AI-Powered NLP to SQL**: Convert natural language queries to SQL using Google Gemini API
- **🔌 Database Connection Manager**: Connect to any PostgreSQL database
- **📊 Schema Explorer**: Visualize and explore database structure
- **🔍 Semantic Search**: Find relevant data using vector embeddings (pgvector)
- **📚 Multi-Source Data Ingestion**: Import from PDFs, text files, and URLs
- **🎤 Voice Assistant**: Query databases using voice commands
- **⚡ Real-Time Execution**: Execute SQL and view results instantly
- **📝 Query Logging**: Track all queries and generated SQL

## 📂 Project Structure

```
talk-to-db-engine/
├── frontend/                 # React + TypeScript Frontend
│   ├── src/
│   │   ├── components/      # Reusable UI components
│   │   ├── pages/           # Page components (6 pages)
│   │   ├── services/        # API utilities
│   │   ├── styles/          # CSS modules
│   │   └── types/           # TypeScript definitions
│   ├── package.json
│   └── vite.config.ts
├── backend/                  # FastAPI Backend
│   ├── app/
│   │   ├── api/
│   │   ├── core/            # Configuration
│   │   ├── models/          # Database models
│   │   ├── services/        # Business logic
│   │   └── main.py
│   └── requirements.txt
├── database/                 # Database scripts
│   └── init.sql
├── .env.example
└── README.md
```

## 🔧 Prerequisites

Before you begin, ensure you have the following installed:

- **Python 3.9+** ([Download](https://www.python.org/downloads/))
- **Node.js 18+** and npm ([Download](https://nodejs.org/))
- **PostgreSQL 12+** ([Download](https://www.postgresql.org/download/))
- **Git** ([Download](https://git-scm.com/downloads))

## 🚀 Quick Start

### 1️⃣ Clone or Navigate to Project

```bash
cd "d:/vs code/final year project/SAMPLE 01"
```

### 2️⃣ Database Setup

**Install PostgreSQL** (if not already installed)

**Create Database:**
```bash
# Open PostgreSQL command line (psql)
psql -U postgres

# Create database
CREATE DATABASE talk_to_db_engine;

# Exit psql
\q
```

**Initialize Database Schema:**
```bash
psql -U postgres -d talk_to_db_engine -f database/init.sql
```

This will:
- Enable pgvector extension
- Create all required tables
- Set up indexes for vector similarity search
- Insert sample data

### 3️⃣ Backend Setup

**Navigate to backend directory:**
```bash
cd backend
```

**Create virtual environment:**
```bash
python -m venv venv
```

**Activate virtual environment:**

Windows:
```bash
venv\Scripts\activate
```

Mac/Linux:
```bash
source venv/bin/activate
```

**Install dependencies:**
```bash
pip install -r requirements.txt
```

**Configure Environment Variables:**

Copy the example env file:
```bash
copy ..\..env.example .env
```

Edit `.env` file and add your credentials:
```env
# Database Configuration
DB_HOST=localhost
DB_PORT=5432
DB_NAME=talk_to_db_engine
DB_USER=postgres
DB_PASSWORD=your_postgres_password

# Gemini API Key (Get from: https://makersuite.google.com/app/apikey)
GEMINI_API_KEY=your_gemini_api_key_here
```

**Start Backend Server:**
```bash
uvicorn app.main:app --reload
```

Backend will run on: `http://localhost:8000`

API Documentation: `http://localhost:8000/docs`

### 4️⃣ Frontend Setup

**Open a new terminal and navigate to frontend:**
```bash
cd frontend
```

**Install dependencies:**
```bash
npm install
```

**Start Development Server:**
```bash
npm run dev
```

Frontend will run on: `http://localhost:5173`

## 🎯 Usage Guide

### 1. **Connect to Database**

- Navigate to **DB Connection** page (🔌 icon)
- Enter your PostgreSQL credentials
- Click **Connect to Database**

### 2. **Explore Schema**

- Go to **Schema Designer** page (📊 icon)
- Browse tables and columns
- View data types and constraints

### 3. **Natural Language Queries**

- Open **Importance Retriever** page (🔍 icon)
- Type a query like: "Show all users created in the last 30 days"
- Click **Generate SQL**
- Review generated SQL
- Click **Execute Query** to see results

### 4. **Ingest External Data**

- Visit **Dataset Collector** page (📚 icon)
- Choose source type (PDF, Text, or URL)
- Upload/paste your content
- Data will be embedded and stored for semantic search

### 5. **Voice Assistant**

- Go to **Voice Assistant** page (🎤 icon)
- Click the microphone button
- Speak your query naturally
- SQL will be auto-generated and executed

## 🔑 Getting Gemini API Key (Free)

1. Visit [Google AI Studio](https://makersuite.google.com/app/apikey)
2. Sign in with your Google account
3. Click **Create API Key**
4. Copy the key and paste it in your `.env` file

> **Note**: Gemini API has a free tier with generous limits. The fallback NLP engine will activate if no API key is provided.

## 📊 API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/api/connect-db` | Connect to PostgreSQL database |
| GET | `/api/schema` | Get database schema metadata |
| POST | `/api/nlp-to-sql` | Convert natural language to SQL |
| POST | `/api/execute-sql` | Execute SQL query |
| POST | `/api/ingest/pdf` | Upload and process PDF |
| POST | `/api/ingest/text` | Ingest text content |
| POST | `/api/ingest/url` | Scrape and ingest URL |
| GET | `/api/datasets` | List ingested datasets |
| POST | `/api/search/similar` | Semantic similarity search |
| GET | `/api/query-logs` | Get query history |

## 🛠️ Technology Stack

### Frontend
- **React 18** - UI framework
- **TypeScript** - Type safety
- **Vite** - Fast build tool
- **React Router** - Navigation
- **Axios** - HTTP client
- **CSS Modules** - Styling

### Backend
- **FastAPI** - Modern Python web framework
- **Google Gemini AI** - NLP to SQL conversion
- **PostgreSQL** - Primary database
- **pgvector** - Vector similarity search
- **SQLAlchemy** - ORM
- **Pydantic** - Data validation
- **SentenceTransformers** - Text embeddings

### AI/ML
- **Gemini Pro** - Primary NLP engine
- **all-MiniLM-L6-v2** - Embedding model (384 dimensions)
- **Pattern-based fallback** - Offline NLP converter

## 🎨 UI Features

- **Clean, Modern Design**: White background with soft shadows
- **Rounded Card UI**: Professional card-based layout
- **Icon Navigation**: Intuitive sidebar with visual icons
- **Terminal-Style Console**: Live output logs
- **Syntax Highlighted SQL**: Easily read generated queries
- **Responsive Tables**: Dynamic result rendering
- **Drag & Drop Upload**: Easy file ingestion
- **Voice Recording Indicator**: Visual feedback for recording

## 🔒 Security Notes

- SQL validation prevents dangerous operations (DROP, TRUNCATE)
- DELETE/UPDATE requires WHERE clause
- Connection credentials stored in environment variables
- CORS configured for frontend origin only

## 🐛 Troubleshooting

### Backend Issues

**Module not found:**
```bash
pip install -r requirements.txt --upgrade
```

**Database connection failed:**
- Verify PostgreSQL is running
- Check credentials in `.env`
- Ensure database `talk_to_db_engine` exists

**pgvector error:**
```bash
# Reinstall pgvector
pip uninstall pgvector
pip install pgvector
```

### Frontend Issues

**Port already in use:**
```bash
# Kill process on port 5173 (Windows)
netstat -ano | findstr :5173
taskkill /PID <PID> /F
```

**Dependencies error:**
```bash
rm -rf node_modules package-lock.json
npm install
```

### Voice Assistant Not Working

- Ensure you're using Chrome/Edge (Web Speech API required)
- Grant microphone permissions when prompted
- Use HTTPS in production (required for microphone access)

## 📈 Future Enhancements

- [ ] Multi-database support (MySQL, MongoDB)
- [ ] Query optimization suggestions
- [ ] Visual query builder
- [ ] Export results (CSV, JSON, Excel)
- [ ] User authentication & authorization
- [ ] Query sharing & collaboration
- [ ] Advanced analytics dashboard
- [ ] Cloud deployment guides

## 📝 License

This project is created for educational and demonstration purposes.

## 🤝 Contributing

Contributions, issues, and feature requests are welcome!

## 👨‍💻 Author

Built with ❤️ using Anti-Gravity AI

---

**Need Help?** Check the [Documentation](docs/ARCHITECTURE.md) or open an issue!
