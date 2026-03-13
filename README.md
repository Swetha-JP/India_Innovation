# 🏛️ MantriMitra - AI Co-Pilot for Public Leaders and Administrators

![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)
![Streamlit](https://img.shields.io/badge/Streamlit-1.31.0-red.svg)
![License](https://img.shields.io/badge/License-MIT-green.svg)

**MantriMitra** is an intelligent AI assistant designed to help government leaders, public administrators, and elected representatives analyze reports, generate speeches, answer constituency questions, and simulate development project impacts.

## 🌟 Features

### 1. 📄 Document Summarization
- Upload government reports (PDF, DOCX, TXT)
- AI-powered summarization with key points extraction
- Executive summary generation
- Store and retrieve documents from local database

### 2. 💬 Multilingual Question Answering
- Ask questions in **Tamil** or **English**
- Context-aware answers using stored documents
- Conversation history tracking
- Source citation support

### 3. 🎤 Speech & Response Generator
- Generate political speeches for any topic
- Create official responses to situations
- Press release generation
- Social media content creation (Twitter, Facebook, Instagram)
- Multiple tone options (formal, inspirational, conversational)

### 4. ✅ Ideology Alignment Checker
- Verify speech alignment with government policies
- Check consistency with manifestos
- Identify potential conflicts
- Provide improvement suggestions

### 5. 🏗️ Constituency Development Simulator
- Simulate development project impacts
- Analyze employment generation
- Predict infrastructure improvements
- Calculate social and economic ROI
- Compare multiple projects
- Estimate project timelines

### 6. 💾 Offline Memory System
- SQLite database for local storage
- Store reports, speeches, conversations, and projects
- No cloud dependency - complete data privacy
- Analytics dashboard for insights

## 🛠️ Technology Stack

- **Frontend**: Streamlit (Web Interface)
- **Backend**: Python 3.8+
- **LLM**: Ollama (Local inference)
- **Orchestration**: LangGraph
- **Database**: SQLite
- **Translation**: Bhashini API (optional)
- **Document Processing**: PyPDF2, python-docx
- **Data Visualization**: Pandas, Plotly

## 📋 Prerequisites

1. **Python 3.8 or higher**
2. **Ollama** installed and running
   - Download from: https://ollama.ai
   - Install at least one model: `ollama pull llama2`

## 🚀 Installation

### Step 1: Clone or Download the Project

```bash
cd mantrimitra
```

### Step 2: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 3: Install and Setup Ollama

**Windows:**
```bash
# Download Ollama from https://ollama.ai/download
# Install and run
ollama serve

# Pull a model (in a new terminal)
ollama pull llama2
```

**Linux/Mac:**
```bash
curl -fsSL https://ollama.ai/install.sh | sh
ollama serve
ollama pull llama2
```

### Step 4: Initialize Database

The database will be automatically created when you first run the application.

### Step 5: Run the Application

```bash
streamlit run app.py
```

The application will open in your default browser at `http://localhost:8501`

## 📁 Project Structure

```
mantrimitra/
│
├── app.py                      # Main Streamlit application
├── summarizer.py               # Document summarization module
├── qa_system.py                # Question answering system
├── speech_generator.py         # Speech generation module
├── simulator.py                # Project impact simulator
├── database.py                 # SQLite database operations
├── utils.py                    # Helper functions
│
├── data/
│   ├── reports/               # Uploaded documents storage
│   └── memory.db              # SQLite database
│
├── models/                    # (Optional) Custom model storage
│
├── requirements.txt           # Python dependencies
└── README.md                  # This file
```

## 💻 Usage Guide

### 1. Document Summarization

1. Navigate to **"📄 Document Summarizer"**
2. Enter document title
3. Upload PDF, DOCX, or TXT file
4. Select summary type (Executive/Detailed/Key Points)
5. Click **"Analyze Document"**
6. View and download summary

### 2. Question Answering

1. Go to **"💬 Q&A System"**
2. Type your question in Tamil or English
3. Enable "Use stored documents" for context-aware answers
4. Click **"Get Answer"**
5. View conversation history in the second tab

### 3. Speech Generation

1. Select **"🎤 Speech Generator"**
2. Enter speech topic
3. Choose duration, tone, and language
4. Click **"Generate Speech"**
5. Download or check alignment with policies

### 4. Project Simulation

1. Navigate to **"🏗️ Project Simulator"**
2. Enter project details (name, type, budget, location, population)
3. Click **"Simulate Impact"**
4. Review comprehensive impact analysis
5. Download report for reference

### 5. Analytics Dashboard

1. Go to **"📊 Analytics Dashboard"**
2. View statistics on reports, speeches, projects
3. Track recent activity
4. Monitor usage patterns

## 🔧 Configuration

### Changing LLM Model

In the sidebar, select from available Ollama models:
- llama2 (default)
- mistral
- codellama
- llama3
- Or any other model you've pulled

### Adding More Models

```bash
ollama pull mistral
ollama pull llama3
```

### Bhashini API Integration (Optional)

To enable real translation:

1. Register at https://bhashini.gov.in/
2. Get API credentials
3. Update `utils.py` with your API key:

```python
def translate_text_bhashini(text, source_lang="en", target_lang="ta"):
    API_KEY = "your_api_key_here"
    # Add actual API implementation
```

## 📊 Database Schema

### Reports Table
- id (PRIMARY KEY)
- title (TEXT)
- content (TEXT)
- summary (TEXT)
- upload_date (TIMESTAMP)

### Conversations Table
- id (PRIMARY KEY)
- question (TEXT)
- answer (TEXT)
- language (TEXT)
- timestamp (TIMESTAMP)

### Speeches Table
- id (PRIMARY KEY)
- topic (TEXT)
- content (TEXT)
- language (TEXT)
- created_date (TIMESTAMP)

### Projects Table
- id (PRIMARY KEY)
- name (TEXT)
- type (TEXT)
- budget (REAL)
- impact_analysis (TEXT)
- created_date (TIMESTAMP)

## 🎯 Use Cases

1. **Government Officials**: Analyze policy documents and generate official responses
2. **Elected Representatives**: Create speeches and track constituency projects
3. **Public Administrators**: Simulate project impacts and make data-driven decisions
4. **Policy Analysts**: Summarize reports and extract key insights
5. **Communication Teams**: Generate press releases and social media content

## 🔒 Privacy & Security

- **100% Local**: All data stored locally in SQLite database
- **No Cloud Dependency**: Ollama runs on your machine
- **Data Privacy**: No external API calls (except optional Bhashini)
- **Offline Capable**: Works without internet connection

## 🐛 Troubleshooting

### Ollama Not Connected

**Error**: "❌ Ollama Not Running"

**Solution**:
```bash
# Start Ollama service
ollama serve
```

### No Models Available

**Error**: "No models found"

**Solution**:
```bash
# Pull a model
ollama pull llama2
```

### PDF Extraction Error

**Error**: "Error extracting PDF"

**Solution**: Ensure PDF is not password-protected or corrupted

### Database Error

**Error**: Database connection issues

**Solution**: Delete `data/memory.db` and restart the application

## 🚀 Future Enhancements

- [ ] Neo4j graph database integration for relationship mapping
- [ ] Advanced analytics with data visualization
- [ ] Multi-user support with authentication
- [ ] Export reports to PDF/Word
- [ ] Voice input/output support
- [ ] Mobile responsive design
- [ ] Integration with government APIs
- [ ] Real-time collaboration features
- [ ] Advanced NLP for sentiment analysis
- [ ] Automated report scheduling

## 🤝 Contributing

Contributions are welcome! Please feel free to submit pull requests or open issues.

## 📄 License

This project is licensed under the MIT License.

## 👥 Authors

Built with ❤️ for public service and good governance.

## 📞 Support

For issues and questions:
- Create an issue on GitHub
- Check documentation
- Review troubleshooting section

## 🙏 Acknowledgments

- **Ollama** for local LLM inference
- **Streamlit** for the amazing web framework
- **LangChain/LangGraph** for AI orchestration
- **Bhashini** for multilingual support
- Open source community

## ⚠️ Disclaimer

MantriMitra is an AI assistant tool. Always verify critical information independently. The AI-generated content should be reviewed by humans before official use.

---

**Version**: 1.0.0  
**Last Updated**: 2024  
**Status**: Production Ready

## 🎓 Quick Start Commands

```bash
# Install dependencies
pip install -r requirements.txt

# Start Ollama (in separate terminal)
ollama serve

# Pull model
ollama pull llama2

# Run application
streamlit run app.py
```

## 📸 Screenshots

### Home Dashboard
The main dashboard provides quick access to all features with an intuitive interface.

### Document Summarizer
Upload and analyze government reports with AI-powered summarization.

### Q&A System
Ask questions in Tamil or English and get context-aware answers.

### Speech Generator
Generate compelling speeches for any occasion with customizable tone and duration.

### Project Simulator
Simulate development projects and analyze their comprehensive impact.

---

**Made in India 🇮🇳 | For Public Service | Powered by AI**
