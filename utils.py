import requests
import json
import PyPDF2
import docx
import os

def extract_text_from_pdf(pdf_file):
    """Extract text from PDF file"""
    try:
        pdf_reader = PyPDF2.PdfReader(pdf_file)
        text = ""
        for page in pdf_reader.pages:
            text += page.extract_text()
        return text
    except Exception as e:
        return f"Error extracting PDF: {str(e)}"

def extract_text_from_docx(docx_file):
    """Extract text from DOCX file"""
    try:
        doc = docx.Document(docx_file)
        text = "\n".join([para.text for para in doc.paragraphs])
        return text
    except Exception as e:
        return f"Error extracting DOCX: {str(e)}"

def translate_text_bhashini(text, source_lang="en", target_lang="ta"):
    """
    Translate text using Bhashini API
    Note: This is a placeholder. You need to register at https://bhashini.gov.in/
    and get API credentials
    """
    # Placeholder implementation
    # In production, use actual Bhashini API
    try:
        # Bhashini API endpoint (example)
        # url = "https://dhruva-api.bhashini.gov.in/services/inference/pipeline"
        # headers = {"Authorization": f"Bearer {API_KEY}"}
        # payload = {...}
        # response = requests.post(url, headers=headers, json=payload)
        
        # For now, return original text with note
        return f"[Translation {source_lang}→{target_lang}]: {text}"
    except Exception as e:
        return text

def detect_language(text):
    """Simple language detection (Tamil vs English)"""
    tamil_chars = sum(1 for c in text if '\u0B80' <= c <= '\u0BFF')
    if tamil_chars > len(text) * 0.3:
        return "ta"
    return "en"

def chunk_text(text, chunk_size=1000):
    """Split text into chunks for processing"""
    words = text.split()
    chunks = []
    current_chunk = []
    current_size = 0
    
    for word in words:
        current_chunk.append(word)
        current_size += len(word) + 1
        if current_size >= chunk_size:
            chunks.append(" ".join(current_chunk))
            current_chunk = []
            current_size = 0
    
    if current_chunk:
        chunks.append(" ".join(current_chunk))
    
    return chunks

def format_speech(content):
    """Format speech with proper structure"""
    sections = content.split("\n\n")
    formatted = ""
    for section in sections:
        if section.strip():
            formatted += section.strip() + "\n\n"
    return formatted

def validate_ollama_connection():
    """Check if Ollama is running"""
    try:
        response = requests.get("http://localhost:11434/api/tags")
        return response.status_code == 200
    except:
        return False

def get_available_models():
    """Get list of available Ollama models"""
    try:
        response = requests.get("http://localhost:11434/api/tags")
        if response.status_code == 200:
            models = response.json().get("models", [])
            return [model["name"] for model in models]
        return []
    except:
        return []
