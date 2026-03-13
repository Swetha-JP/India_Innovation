# MantriMitra User Guide

## Table of Contents
1. [Getting Started](#getting-started)
2. [Feature Guide](#feature-guide)
3. [Best Practices](#best-practices)
4. [Troubleshooting](#troubleshooting)
5. [FAQ](#faq)

---

## Getting Started

### First Time Setup

1. **Install Dependencies**
   ```bash
   pip install -r requirements.txt
   ```

2. **Install Ollama**
   - Download from https://ollama.ai
   - Install and start the service
   - Pull a model: `ollama pull llama2`

3. **Launch Application**
   ```bash
   streamlit run app.py
   ```
   OR double-click `start.bat` (Windows)

### System Requirements

- **OS**: Windows 10/11, Linux, macOS
- **RAM**: Minimum 8GB (16GB recommended)
- **Storage**: 10GB free space
- **Python**: 3.8 or higher
- **Internet**: Required for initial setup only

---

## Feature Guide

### 1. Document Summarizer

**Purpose**: Analyze and summarize government reports, policies, and documents.

**How to Use**:
1. Navigate to "📄 Document Summarizer"
2. Enter a descriptive title for your document
3. Upload PDF, DOCX, or TXT file
4. Select summary type:
   - **Executive Summary**: Brief overview for quick reading
   - **Detailed Summary**: Comprehensive analysis
   - **Key Points Only**: Bullet-point highlights
5. Click "Analyze Document"
6. Review and download the summary

**Tips**:
- Use descriptive titles for easy retrieval
- Executive summaries are best for quick briefings
- Detailed summaries are ideal for comprehensive understanding
- All documents are stored in the database for future reference

**Example Use Cases**:
- Summarizing annual budget reports
- Analyzing policy documents
- Extracting key points from committee reports
- Creating briefing notes for meetings

---

### 2. Q&A System

**Purpose**: Ask questions about stored documents and get intelligent answers.

**How to Use**:
1. Go to "💬 Q&A System"
2. Type your question in Tamil or English
3. Enable "Use stored documents" for context-aware answers
4. Click "Get Answer"
5. View the answer and detected language

**Advanced Features**:
- **Show Sources**: Enable to see which documents were used
- **Conversation History**: View past Q&A sessions
- **Quick Questions**: Use pre-defined questions for common queries

**Tips**:
- Be specific in your questions
- Use stored documents option for better accuracy
- Review conversation history for reference
- Questions can be in Tamil or English

**Example Questions**:
- "What is the budget allocation for education?"
- "Summarize the key points of the latest policy"
- "What are the main development projects?"
- "List all welfare schemes mentioned in reports"

---

### 3. Speech Generator

**Purpose**: Create political speeches, official responses, and public communications.

**How to Use**:

#### Generate Speech:
1. Select "🎤 Speech Generator"
2. Enter speech topic
3. Choose duration (3, 5, 10, or 15 minutes)
4. Select tone:
   - **Formal**: Official government communication
   - **Inspirational**: Motivational public address
   - **Conversational**: Relatable community speech
5. Select language (English/Tamil)
6. Click "Generate Speech"

#### Press Release:
1. Go to "Press Release" tab
2. Enter event/announcement name
3. Add 3 key points
4. Click "Generate Press Release"
5. Download formatted release

#### Social Media:
1. Select "Social Media" tab
2. Enter topic
3. Choose platform (Twitter/Facebook/Instagram)
4. Generate platform-optimized content

**Tips**:
- Review and edit generated content before use
- Use ideology checker to verify alignment
- Save important speeches for future reference
- Customize tone based on audience

---

### 4. Ideology Alignment Checker

**Purpose**: Verify if communications align with government policies and principles.

**How to Use**:
1. Navigate to "✅ Ideology Checker"
2. Paste speech or content to check
3. Choose check type:
   - **General Principles**: Check against standard governance principles
   - **Custom Policy**: Compare with specific policy document
4. If custom, paste policy document
5. Click "Check Alignment"
6. Review analysis and recommendations

**What It Checks**:
- Policy consistency
- Message alignment
- Potential conflicts
- Improvement suggestions
- Overall appropriateness

**Tips**:
- Use before finalizing important speeches
- Check against party manifesto for political speeches
- Review suggestions carefully
- Use for quality assurance

---

### 5. Project Simulator

**Purpose**: Simulate and analyze the impact of development projects.

**How to Use**:

#### Simulate Project:
1. Go to "🏗️ Project Simulator"
2. Enter project details:
   - Name
   - Type (Healthcare, Education, Infrastructure, etc.)
   - Budget (in Lakhs)
   - Location
   - Population affected
3. Click "Simulate Impact"
4. Review comprehensive analysis

**Analysis Includes**:
- Employment impact (direct and indirect)
- Infrastructure development
- Economic impact
- Social benefits
- Environmental considerations
- Timeline estimates
- Risk assessment
- Success metrics

#### Compare Projects:
1. Go to "Compare Projects" tab
2. Enter details for two projects
3. Click "Compare Projects"
4. Review comparative analysis and recommendations

#### ROI Calculator:
1. Select "ROI Calculator" tab
2. Enter project type and investment
3. List expected benefits
4. Get economic and social ROI analysis

**Tips**:
- Be realistic with budget estimates
- Consider population impact carefully
- Use comparison feature for prioritization
- Save analyses for future reference
- Share reports with stakeholders

---

### 6. Analytics Dashboard

**Purpose**: View insights and statistics from your data.

**Features**:
- Total reports uploaded
- Speeches generated
- Projects simulated
- Conversation count
- Recent activity timeline
- Project overview table

**How to Use**:
1. Navigate to "📊 Analytics Dashboard"
2. View metrics at the top
3. Scroll for recent activity
4. Review project overview table

**Tips**:
- Check regularly for usage patterns
- Use for progress tracking
- Share metrics in reports
- Monitor system utilization

---

### 7. Knowledge Base

**Purpose**: Quick access to government scheme information.

**How to Use**:
1. Go to "📚 Knowledge Base"
2. Enter scheme name
3. Click "Get Information"
4. Review detailed scheme information

**Popular Schemes Available**:
- PM-KISAN
- Ayushman Bharat
- MGNREGA
- PM Awas Yojana
- Swachh Bharat Mission
- Digital India

**Tips**:
- Use for quick reference
- Share information with constituents
- Stay updated on scheme details
- Use in speeches and communications

---

## Best Practices

### Document Management
1. Use clear, descriptive titles
2. Upload documents regularly
3. Review summaries for accuracy
4. Organize by category or date
5. Keep original files as backup

### Question Answering
1. Ask specific questions
2. Use context when available
3. Verify critical information
4. Save important conversations
5. Review history periodically

### Speech Generation
1. Provide clear topics
2. Choose appropriate tone
3. Review and edit content
4. Check alignment before use
5. Customize for audience

### Project Simulation
1. Use accurate data
2. Be realistic with estimates
3. Consider all factors
4. Compare alternatives
5. Document decisions

### Data Privacy
1. Don't upload sensitive personal data
2. Review content before sharing
3. Keep database secure
4. Regular backups recommended
5. Use offline mode for sensitive work

---

## Troubleshooting

### Ollama Connection Issues

**Problem**: "Ollama Not Running" error

**Solutions**:
1. Start Ollama service: `ollama serve`
2. Check if port 11434 is available
3. Restart Ollama service
4. Verify installation: `ollama --version`

### No Models Available

**Problem**: "No models found" warning

**Solutions**:
1. Pull a model: `ollama pull llama2`
2. Check available models: `ollama list`
3. Try alternative models: `ollama pull mistral`

### Slow Performance

**Problem**: Application is slow

**Solutions**:
1. Use smaller models (llama2 instead of llama3)
2. Close other applications
3. Increase system RAM
4. Reduce document size
5. Clear browser cache

### Database Errors

**Problem**: Database connection issues

**Solutions**:
1. Check if data folder exists
2. Verify write permissions
3. Delete and recreate database
4. Restart application

### Upload Failures

**Problem**: Cannot upload documents

**Solutions**:
1. Check file format (PDF, DOCX, TXT)
2. Verify file is not corrupted
3. Ensure file size is reasonable (<50MB)
4. Check disk space
5. Try different file

---

## FAQ

**Q: Is my data secure?**
A: Yes, all data is stored locally on your machine. No cloud uploads.

**Q: Can I use this offline?**
A: Yes, once Ollama models are downloaded, it works completely offline.

**Q: Which model should I use?**
A: Start with llama2. For better quality, try llama3 or mistral.

**Q: How do I backup my data?**
A: Copy the `data/memory.db` file to a safe location.

**Q: Can multiple users use this?**
A: Currently single-user. Multi-user support planned for future.

**Q: Does it really support Tamil?**
A: Basic Tamil support is included. For full translation, integrate Bhashini API.

**Q: How accurate are the simulations?**
A: Simulations are AI-generated estimates. Always verify with experts.

**Q: Can I export data?**
A: Yes, use download buttons for summaries, speeches, and analyses.

**Q: What if I find a bug?**
A: Report issues on GitHub or contact support.

**Q: Is this free to use?**
A: Yes, completely free and open source.

---

## Support

For additional help:
- Check README.md for detailed documentation
- Review troubleshooting section
- Check Ollama documentation: https://ollama.ai/docs
- Streamlit documentation: https://docs.streamlit.io

---

**Version**: 1.0.0
**Last Updated**: 2024

**Remember**: MantriMitra is an AI assistant. Always verify critical information independently before making important decisions.
