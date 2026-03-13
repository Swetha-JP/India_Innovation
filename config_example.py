# MantriMitra Configuration File
# Copy this to config.py and customize as needed

# Ollama Configuration
OLLAMA_HOST = "http://localhost:11434"
DEFAULT_MODEL = "llama2"

# Database Configuration
DATABASE_PATH = "data/memory.db"

# File Upload Configuration
MAX_FILE_SIZE_MB = 50
ALLOWED_EXTENSIONS = ['pdf', 'docx', 'txt']

# Document Processing
CHUNK_SIZE = 3000  # Characters per chunk for large documents
MAX_CHUNKS = 3     # Maximum chunks to process

# Speech Generation
DEFAULT_SPEECH_DURATION = "5 minutes"
DEFAULT_TONE = "formal"
DEFAULT_LANGUAGE = "en"

# Project Simulation
DEFAULT_CURRENCY = "₹"
BUDGET_MULTIPLIER = 100000  # Convert lakhs to rupees

# UI Configuration
PAGE_TITLE = "MantriMitra - AI Co-Pilot for Public Leaders"
PAGE_ICON = "🏛️"
LAYOUT = "wide"

# Feature Flags
ENABLE_TRANSLATION = False  # Set to True when Bhashini API is configured
ENABLE_VOICE_INPUT = False  # Future feature
ENABLE_EXPORT_PDF = False   # Future feature

# Bhashini API Configuration (Optional)
BHASHINI_API_KEY = ""
BHASHINI_API_URL = "https://dhruva-api.bhashini.gov.in/services/inference/pipeline"

# Analytics
TRACK_USAGE = True
CONVERSATION_HISTORY_LIMIT = 100

# Project Types
PROJECT_TYPES = [
    "Healthcare",
    "Education", 
    "Infrastructure",
    "Water Supply",
    "Sanitation",
    "Transportation",
    "Agriculture",
    "Energy",
    "Other"
]

# Speech Tones
SPEECH_TONES = ["formal", "inspirational", "conversational"]

# Supported Languages
LANGUAGES = {
    "en": "English",
    "ta": "Tamil"
}

# Social Media Platforms
SOCIAL_PLATFORMS = {
    "twitter": {"char_limit": 280, "name": "Twitter/X"},
    "facebook": {"char_limit": 500, "name": "Facebook"},
    "instagram": {"char_limit": 300, "name": "Instagram"}
}

# Summary Types
SUMMARY_TYPES = [
    "Executive Summary",
    "Detailed Summary", 
    "Key Points Only"
]

# Quick Questions (Customize for your use case)
QUICK_QUESTIONS = [
    "What are the main development projects in progress?",
    "Summarize the latest policy changes",
    "What is the budget allocation for education?",
    "List the key welfare schemes"
]

# Popular Government Schemes (Customize for your region)
POPULAR_SCHEMES = [
    "PM-KISAN (Pradhan Mantri Kisan Samman Nidhi)",
    "Ayushman Bharat",
    "MGNREGA (Mahatma Gandhi National Rural Employment Guarantee Act)",
    "PM Awas Yojana",
    "Swachh Bharat Mission",
    "Digital India"
]

# Color Scheme (Streamlit theme)
THEME = {
    "primaryColor": "#1f77b4",
    "backgroundColor": "#ffffff",
    "secondaryBackgroundColor": "#f0f2f6",
    "textColor": "#262730"
}

# Logging
LOG_LEVEL = "INFO"
LOG_FILE = "mantrimitra.log"

# Backup Configuration
AUTO_BACKUP = False
BACKUP_INTERVAL_DAYS = 7
BACKUP_PATH = "backups/"

# Performance
CACHE_ENABLED = True
CACHE_TTL_SECONDS = 3600

# Security
REQUIRE_PASSWORD = False  # Future feature
SESSION_TIMEOUT_MINUTES = 60

# Export Options
EXPORT_FORMATS = ["txt", "md"]  # Future: pdf, docx

# Model Preferences (in order of preference)
PREFERRED_MODELS = [
    "llama2",
    "llama3", 
    "mistral",
    "codellama"
]

# API Rate Limiting (for future API features)
API_RATE_LIMIT = 100  # requests per hour
API_TIMEOUT_SECONDS = 30

# Notification Settings
ENABLE_NOTIFICATIONS = False
NOTIFICATION_SOUND = True

# Data Retention
KEEP_CONVERSATIONS_DAYS = 365
KEEP_REPORTS_DAYS = 0  # 0 = forever
AUTO_CLEANUP = False

# Advanced Features (Future)
ENABLE_GRAPH_DB = False  # Neo4j integration
ENABLE_VECTOR_SEARCH = False  # Semantic search
ENABLE_MULTI_USER = False  # Multi-user support
ENABLE_API_SERVER = False  # REST API

# Custom Prompts (Advanced users can modify)
SYSTEM_PROMPT = "You are MantriMitra, an AI assistant for government leaders and administrators."

SUMMARIZATION_PROMPT_TEMPLATE = """Summarize the following government report:

{text}

Provide a structured summary with:
- Main objectives
- Key findings
- Important statistics
- Recommendations"""

QA_PROMPT_TEMPLATE = """You are MantriMitra, an AI assistant for government leaders and administrators.

Context from stored documents:
{context}

Question: {question}

Provide a clear, accurate answer based on the context.

Answer:"""

# End of Configuration
