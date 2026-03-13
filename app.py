import streamlit as st
import os
from datetime import datetime
import pandas as pd

# Import custom modules
from database import init_database, get_all_reports, get_all_speeches, get_all_projects, get_recent_conversations
from summarizer import summarize_document, extract_key_points, generate_executive_summary
from qa_system import answer_question, answer_with_sources, ask_about_scheme
from speech_generator import generate_speech, check_ideology_alignment, generate_official_response, generate_press_release, generate_social_media_post
from simulator import simulate_project_impact, compare_projects, estimate_project_timeline, analyze_constituency_needs, calculate_roi
from utils import extract_text_from_pdf, extract_text_from_docx, validate_ollama_connection, get_available_models, detect_language

# Page configuration
st.set_page_config(
    page_title="MantriMitra - AI Co-Pilot for Public Leaders",
    page_icon="🏛️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS - Professional Theme
st.markdown("""
<style>
    .main-header {
        font-size: 2.5rem;
        text-align: center;
        padding: 2rem;
        background: linear-gradient(135deg, #1E88E5 0%, #1565C0 100%);
        color: white;
        border-radius: 15px;
        margin-bottom: 2rem;
        box-shadow: 0 4px 6px rgba(0,0,0,0.1);
    }
    .feature-box {
        padding: 1.5rem;
        border-radius: 12px;
        background: linear-gradient(135deg, #F5F7FA 0%, #E8EBF0 100%);
        margin: 1rem 0;
        border: 1px solid #D1D9E6;
        transition: transform 0.2s;
    }
    .feature-box:hover {
        transform: translateY(-2px);
        box-shadow: 0 4px 12px rgba(0,0,0,0.1);
    }
    .success-box {
        padding: 1.5rem;
        background-color: #E8F5E9;
        border-left: 5px solid #4CAF50;
        border-radius: 8px;
        margin: 1rem 0;
        box-shadow: 0 2px 4px rgba(0,0,0,0.05);
    }
    .info-box {
        padding: 1.5rem;
        background-color: #E3F2FD;
        border-left: 5px solid #2196F3;
        border-radius: 8px;
        margin: 1rem 0;
        box-shadow: 0 2px 4px rgba(0,0,0,0.05);
    }
    .warning-box {
        padding: 1.5rem;
        background-color: #FFF3E0;
        border-left: 5px solid #FF9800;
        border-radius: 8px;
        margin: 1rem 0;
        box-shadow: 0 2px 4px rgba(0,0,0,0.05);
    }
    .error-box {
        padding: 1.5rem;
        background-color: #FFEBEE;
        border-left: 5px solid #F44336;
        border-radius: 8px;
        margin: 1rem 0;
        box-shadow: 0 2px 4px rgba(0,0,0,0.05);
    }
    h1, h2, h3 {
        color: #1565C0;
    }
    .stButton>button {
        border-radius: 8px;
        font-weight: 600;
    }
</style>
""", unsafe_allow_html=True)

# Initialize database
init_database()

# Initialize session state
if 'model' not in st.session_state:
    st.session_state.model = "llama2"
if 'chat_history' not in st.session_state:
    st.session_state.chat_history = []

# Sidebar
with st.sidebar:
    st.image("https://img.icons8.com/fluency/96/government.png", width=80)
    st.title("🏛️ MantriMitra")
    st.markdown("*AI Co-Pilot for Public Leaders*")
    st.markdown("---")
    
    # Check Ollama connection
    ollama_status = validate_ollama_connection()
    if ollama_status:
        st.success("✅ Ollama Connected")
        available_models = get_available_models()
        if available_models:
            st.session_state.model = st.selectbox("Select Model", available_models, index=0)
            st.session_state.ollama_ready = True
        else:
            st.warning("⚠️ No Models Found")
            st.markdown("""
            **Setup Required:**
            1. Open PowerShell
            2. Run: `cd C:\\Users\\jpswe\\AppData\\Local\\Programs\\Ollama`
            3. Run: `.\\ollama.exe pull llama2`
            4. Wait for download (5-15 min)
            5. Refresh this page
            """)
            st.session_state.ollama_ready = False
    else:
        st.error("❌ Ollama Not Running")
        st.markdown("""
        **Start Ollama:**
        1. Open PowerShell
        2. Run: `cd C:\\Users\\jpswe\\AppData\\Local\\Programs\\Ollama`
        3. Run: `.\\ollama.exe serve`
        4. Keep that window open
        5. Refresh this page
        """)
        st.session_state.ollama_ready = False
    
    st.markdown("---")
    
    # Navigation
    st.subheader("📋 Navigation")
    page = st.radio(
        "Select Feature",
        [
            "🏠 Home",
            "📄 Document Summarizer",
            "💬 Q&A System",
            "🎤 Speech Generator",
            "✅ Ideology Checker",
            "🏗️ Project Simulator",
            "📊 Analytics Dashboard",
            "📚 Knowledge Base"
        ]
    )
    
    st.markdown("---")
    st.caption("Powered by Ollama & LangGraph")
    st.caption("Version 1.0.0")

# Main content area
if page == "🏠 Home":
    st.markdown('<div class="main-header">🏛️ MantriMitra - AI Co-Pilot for Public Leaders</div>', unsafe_allow_html=True)
    
    st.markdown("""
    ### Welcome to MantriMitra! 🙏
    
    Your intelligent assistant for government administration, policy analysis, and constituency management.
    """)
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.markdown("""
        <div class="feature-box">
        <h3>📄 Document Analysis</h3>
        <p>Upload and analyze government reports, policies, and documents with AI-powered summarization.</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
        <div class="feature-box">
        <h3>💬 Smart Q&A</h3>
        <p>Ask questions in Tamil or English and get instant answers from your knowledge base.</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col3:
        st.markdown("""
        <div class="feature-box">
        <h3>🎤 Speech Generation</h3>
        <p>Generate compelling speeches and official responses for any occasion.</p>
        </div>
        """, unsafe_allow_html=True)
    
    col4, col5, col6 = st.columns(3)
    
    with col4:
        st.markdown("""
        <div class="feature-box">
        <h3>✅ Policy Alignment</h3>
        <p>Check if your communications align with government policies and manifestos.</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col5:
        st.markdown("""
        <div class="feature-box">
        <h3>🏗️ Project Impact</h3>
        <p>Simulate and analyze the impact of development projects on your constituency.</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col6:
        st.markdown("""
        <div class="feature-box">
        <h3>📊 Analytics</h3>
        <p>View insights and analytics from your stored data and interactions.</p>
        </div>
        """, unsafe_allow_html=True)
    
    st.markdown("---")
    
    st.subheader("🚀 Quick Start Guide")
    st.markdown("""
    1. **Upload Documents**: Go to Document Summarizer to upload reports
    2. **Ask Questions**: Use Q&A System to query your knowledge base
    3. **Generate Content**: Create speeches and official responses
    4. **Simulate Projects**: Analyze development project impacts
    5. **Review Analytics**: Check your dashboard for insights
    """)
    
    st.info("💡 **Tip**: Make sure Ollama is running with at least one model installed (e.g., `ollama pull llama2`)")

elif page == "📄 Document Summarizer":
    st.title("📄 Document Summarizer")
    st.markdown("Upload government reports, policies, or documents for AI-powered analysis.")
    
    tab1, tab2, tab3 = st.tabs(["📤 Upload & Summarize", "📚 Stored Reports", "🔍 Extract Key Points"])
    
    with tab1:
        st.subheader("Upload Document")
        
        doc_title = st.text_input("Document Title", placeholder="e.g., Annual Budget Report 2024")
        uploaded_file = st.file_uploader("Choose a file", type=['pdf', 'docx', 'txt'])
        
        col1, col2 = st.columns(2)
        with col1:
            summary_type = st.selectbox("Summary Type", ["Executive Summary", "Detailed Summary", "Key Points Only"])
        with col2:
            language = st.selectbox("Output Language", ["English", "Tamil"])
        
        if st.button("📊 Analyze Document", type="primary"):
            if not st.session_state.get('ollama_ready', False):
                st.error("⚠️ AI Model not ready. Please install Ollama model first (see sidebar).")
            elif uploaded_file and doc_title:
                with st.spinner("Processing document..."):
                    # Extract text
                    if uploaded_file.type == "application/pdf":
                        text = extract_text_from_pdf(uploaded_file)
                    elif uploaded_file.type == "application/vnd.openxmlformats-officedocument.wordprocessingml.document":
                        text = extract_text_from_docx(uploaded_file)
                    else:
                        text = uploaded_file.read().decode('utf-8')
                    
                    # Generate summary
                    if summary_type == "Executive Summary":
                        summary = generate_executive_summary(text, st.session_state.model)
                    elif summary_type == "Key Points Only":
                        summary = extract_key_points(text, st.session_state.model)
                    else:
                        summary = summarize_document(text, st.session_state.model)
                    
                    # Save to database
                    from database import save_report
                    report_id = save_report(doc_title, text, summary)
                    
                    st.success(f"✅ Document analyzed successfully! (Report ID: {report_id})")
                    
                    st.markdown("### 📋 Summary")
                    st.markdown(f'<div class="success-box">{summary}</div>', unsafe_allow_html=True)
                    
                    # Download option
                    st.download_button(
                        label="📥 Download Summary",
                        data=summary,
                        file_name=f"{doc_title}_summary.txt",
                        mime="text/plain"
                    )
            else:
                st.warning("Please provide both document title and file.")
    
    with tab2:
        st.subheader("📚 Stored Reports")
        reports = get_all_reports()
        
        if reports:
            df = pd.DataFrame(reports, columns=["ID", "Title", "Summary", "Upload Date"])
            st.dataframe(df, use_container_width=True)
            
            selected_id = st.number_input("Enter Report ID to view details", min_value=1, step=1)
            if st.button("View Report"):
                from database import get_report_by_id
                report = get_report_by_id(selected_id)
                if report:
                    st.markdown(f"### {report[1]}")
                    st.markdown(f"**Uploaded:** {report[4]}")
                    st.markdown("#### Summary")
                    st.info(report[3])
                    with st.expander("View Full Content"):
                        st.text(report[2][:5000])
                else:
                    st.error("Report not found.")
        else:
            st.info("No reports stored yet. Upload your first document!")
    
    with tab3:
        st.subheader("🔍 Extract Key Points")
        text_input = st.text_area("Paste text to extract key points", height=200)
        num_points = st.slider("Number of key points", 3, 10, 5)
        
        if st.button("Extract Points"):
            if text_input:
                with st.spinner("Extracting key points..."):
                    points = extract_key_points(text_input, st.session_state.model, num_points)
                    st.markdown("### Key Points")
                    st.success(points)
            else:
                st.warning("Please enter some text.")

elif page == "💬 Q&A System":
    st.title("💬 Multilingual Q&A System")
    st.markdown("Ask questions in Tamil or English about your documents and policies.")
    
    tab1, tab2 = st.tabs(["❓ Ask Question", "📜 Conversation History"])
    
    with tab1:
        st.subheader("Ask Your Question")
        
        col1, col2 = st.columns([3, 1])
        with col1:
            question = st.text_area("Enter your question (Tamil or English)", height=100, 
                                   placeholder="e.g., What are the key points in the latest budget report?")
        with col2:
            use_context = st.checkbox("Use stored documents", value=True)
            show_sources = st.checkbox("Show sources", value=False)
        
        if st.button("🔍 Get Answer", type="primary"):
            if not st.session_state.get('ollama_ready', False):
                st.error("⚠️ AI Model not ready. Please install Ollama model first (see sidebar).")
            elif question:
                with st.spinner("Thinking..."):
                    if show_sources:
                        result = answer_with_sources(question, st.session_state.model)
                        st.markdown("### 💡 Answer")
                        st.markdown(f'<div class="info-box">{result["answer"]}</div>', unsafe_allow_html=True)
                        
                        if result["sources"]:
                            st.markdown("### 📚 Sources")
                            for source in result["sources"]:
                                st.caption(f"• {source}")
                    else:
                        answer, lang = answer_question(question, st.session_state.model, use_context)
                        detected_lang = "Tamil" if lang == "ta" else "English"
                        
                        st.markdown("### 💡 Answer")
                        st.markdown(f'<div class="info-box">{answer}</div>', unsafe_allow_html=True)
                        st.caption(f"Detected language: {detected_lang}")
                    
                    # Add to chat history
                    st.session_state.chat_history.append({"q": question, "a": answer if not show_sources else result["answer"]})
            else:
                st.warning("Please enter a question.")
        
        st.markdown("---")
        st.subheader("🎯 Quick Questions")
        quick_questions = [
            "What are the main development projects in progress?",
            "Summarize the latest policy changes",
            "What is the budget allocation for education?",
            "List the key welfare schemes"
        ]
        
        for q in quick_questions:
            if st.button(q, key=f"quick_{q}"):
                with st.spinner("Getting answer..."):
                    answer, lang = answer_question(q, st.session_state.model, use_context)
                    st.markdown(f'<div class="info-box">{answer}</div>', unsafe_allow_html=True)
    
    with tab2:
        st.subheader("📜 Recent Conversations")
        conversations = get_recent_conversations(20)
        
        if conversations:
            for i, conv in enumerate(conversations):
                with st.expander(f"Q: {conv[0][:100]}... ({conv[3]})"):
                    st.markdown(f"**Question:** {conv[0]}")
                    st.markdown(f"**Answer:** {conv[1]}")
                    st.caption(f"Language: {conv[2]} | Time: {conv[3]}")
        else:
            st.info("No conversation history yet.")

elif page == "🎤 Speech Generator":
    st.title("🎤 Speech & Response Generator")
    st.markdown("Generate compelling speeches, official responses, and social media content.")
    
    tab1, tab2, tab3, tab4 = st.tabs(["🎤 Generate Speech", "📰 Press Release", "📱 Social Media", "📚 Saved Speeches"])
    
    with tab1:
        st.subheader("Generate Political Speech")
        
        col1, col2 = st.columns(2)
        with col1:
            topic = st.text_input("Speech Topic", placeholder="e.g., Education Reform Initiative")
            duration = st.selectbox("Duration", ["3 minutes", "5 minutes", "10 minutes", "15 minutes"])
        with col2:
            tone = st.selectbox("Tone", ["formal", "inspirational", "conversational"])
            language = st.selectbox("Language", ["en", "ta"])
        
        if st.button("✨ Generate Speech", type="primary"):
            if not st.session_state.get('ollama_ready', False):
                st.error("⚠️ AI Model not ready. Please install Ollama model first (see sidebar).")
            elif topic:
                with st.spinner("Crafting your speech..."):
                    speech = generate_speech(topic, language, tone, duration, st.session_state.model)
                    
                    st.markdown("### 🎤 Generated Speech")
                    st.markdown(f'<div class="success-box">{speech}</div>', unsafe_allow_html=True)
                    
                    col1, col2 = st.columns(2)
                    with col1:
                        st.download_button(
                            label="📥 Download Speech",
                            data=speech,
                            file_name=f"speech_{topic.replace(' ', '_')}.txt",
                            mime="text/plain"
                        )
                    with col2:
                        if st.button("🔍 Check Alignment"):
                            with st.spinner("Analyzing alignment..."):
                                alignment = check_ideology_alignment(speech, "", st.session_state.model)
                                st.markdown("### ✅ Alignment Analysis")
                                st.info(alignment)
            else:
                st.warning("Please enter a topic.")
        
        st.markdown("---")
        st.subheader("📝 Official Response Generator")
        situation = st.text_area("Describe the situation", height=100)
        if st.button("Generate Response"):
            if situation:
                with st.spinner("Generating response..."):
                    response = generate_official_response(situation, st.session_state.model)
                    st.markdown("### 📝 Official Response")
                    st.success(response)
            else:
                st.warning("Please describe the situation.")
    
    with tab2:
        st.subheader("📰 Press Release Generator")
        
        event = st.text_input("Event/Announcement", placeholder="e.g., Launch of New Healthcare Initiative")
        
        st.markdown("**Key Points** (one per line)")
        key_point_1 = st.text_input("Point 1", key="pr1")
        key_point_2 = st.text_input("Point 2", key="pr2")
        key_point_3 = st.text_input("Point 3", key="pr3")
        
        if st.button("📰 Generate Press Release"):
            key_points = [p for p in [key_point_1, key_point_2, key_point_3] if p]
            if event and key_points:
                with st.spinner("Creating press release..."):
                    press_release = generate_press_release(event, key_points, st.session_state.model)
                    st.markdown("### 📰 Press Release")
                    st.markdown(f'<div class="success-box">{press_release}</div>', unsafe_allow_html=True)
                    
                    st.download_button(
                        label="📥 Download Press Release",
                        data=press_release,
                        file_name=f"press_release_{event.replace(' ', '_')}.txt",
                        mime="text/plain"
                    )
            else:
                st.warning("Please provide event name and at least one key point.")
    
    with tab3:
        st.subheader("📱 Social Media Content Generator")
        
        col1, col2 = st.columns(2)
        with col1:
            sm_topic = st.text_input("Topic", placeholder="e.g., New road construction project")
        with col2:
            platform = st.selectbox("Platform", ["twitter", "facebook", "instagram"])
        
        if st.button("📱 Generate Post"):
            if sm_topic:
                with st.spinner("Creating post..."):
                    post = generate_social_media_post(sm_topic, platform, st.session_state.model)
                    st.markdown(f"### 📱 {platform.title()} Post")
                    st.success(post)
            else:
                st.warning("Please enter a topic.")
    
    with tab4:
        st.subheader("📚 Saved Speeches")
        speeches = get_all_speeches()
        
        if speeches:
            df = pd.DataFrame(speeches, columns=["ID", "Topic", "Language", "Created Date"])
            st.dataframe(df, use_container_width=True)
        else:
            st.info("No speeches saved yet.")

elif page == "✅ Ideology Checker":
    st.title("✅ Ideology & Policy Alignment Checker")
    st.markdown("Verify if your communications align with government policies and manifestos.")
    
    col1, col2 = st.columns([2, 1])
    
    with col1:
        st.subheader("Speech/Content to Check")
        content_to_check = st.text_area("Enter speech or content", height=200)
    
    with col2:
        st.subheader("Options")
        check_type = st.radio("Check Against", ["General Principles", "Custom Policy Document"])
    
    if check_type == "Custom Policy Document":
        policy_doc = st.text_area("Paste policy document or manifesto", height=150)
    else:
        policy_doc = ""
    
    if st.button("🔍 Check Alignment", type="primary"):
        if content_to_check:
            with st.spinner("Analyzing alignment..."):
                alignment_result = check_ideology_alignment(content_to_check, policy_doc, st.session_state.model)
                
                st.markdown("### ✅ Alignment Analysis")
                st.markdown(f'<div class="info-box">{alignment_result}</div>', unsafe_allow_html=True)
        else:
            st.warning("Please enter content to check.")
    
    st.markdown("---")
    st.info("💡 **Tip**: This tool helps ensure your public communications are consistent with stated policies and principles.")

elif page == "🏗️ Project Simulator":
    st.title("🏗️ Constituency Development Project Simulator")
    st.markdown("Simulate and analyze the impact of development projects.")
    
    tab1, tab2, tab3 = st.tabs(["🏗️ Simulate Project", "⚖️ Compare Projects", "📈 ROI Calculator"])
    
    with tab1:
        st.subheader("Project Impact Simulation")
        
        col1, col2 = st.columns(2)
        
        with col1:
            project_name = st.text_input("Project Name", placeholder="e.g., District Hospital Construction")
            project_type = st.selectbox("Project Type", [
                "Healthcare", "Education", "Infrastructure", "Water Supply",
                "Sanitation", "Transportation", "Agriculture", "Energy", "Other"
            ])
            budget = st.number_input("Budget (₹ in Lakhs)", min_value=1.0, value=100.0, step=10.0)
        
        with col2:
            location = st.text_input("Location", placeholder="e.g., Constituency Name")
            population = st.number_input("Population Affected", min_value=100, value=10000, step=1000)
        
        if st.button("🚀 Simulate Impact", type="primary"):
            if not st.session_state.get('ollama_ready', False):
                st.error("⚠️ AI Model not ready. Please install Ollama model first (see sidebar).")
            elif project_name and location:
                with st.spinner("Analyzing project impact..."):
                    impact = simulate_project_impact(
                        project_name, project_type, budget * 100000, 
                        location, population, st.session_state.model
                    )
                    
                    st.markdown("### 📊 Impact Analysis")
                    st.markdown(f'<div class="success-box">{impact}</div>', unsafe_allow_html=True)
                    
                    st.download_button(
                        label="📥 Download Analysis",
                        data=impact,
                        file_name=f"impact_analysis_{project_name.replace(' ', '_')}.txt",
                        mime="text/plain"
                    )
            else:
                st.warning("Please fill in all required fields.")
        
        st.markdown("---")
        st.subheader("📋 Saved Projects")
        projects = get_all_projects()
        if projects:
            df = pd.DataFrame(projects, columns=["ID", "Name", "Type", "Budget", "Created Date"])
            st.dataframe(df, use_container_width=True)
        else:
            st.info("No projects simulated yet.")
    
    with tab2:
        st.subheader("⚖️ Compare Two Projects")
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.markdown("**Project 1**")
            p1_name = st.text_input("Name", key="p1_name")
            p1_type = st.selectbox("Type", ["Healthcare", "Education", "Infrastructure"], key="p1_type")
            p1_budget = st.number_input("Budget (₹ Lakhs)", min_value=1.0, value=50.0, key="p1_budget")
        
        with col2:
            st.markdown("**Project 2**")
            p2_name = st.text_input("Name", key="p2_name")
            p2_type = st.selectbox("Type", ["Healthcare", "Education", "Infrastructure"], key="p2_type")
            p2_budget = st.number_input("Budget (₹ Lakhs)", min_value=1.0, value=50.0, key="p2_budget")
        
        if st.button("⚖️ Compare Projects"):
            if p1_name and p2_name:
                project1 = {"name": p1_name, "type": p1_type, "budget": p1_budget}
                project2 = {"name": p2_name, "type": p2_type, "budget": p2_budget}
                
                with st.spinner("Comparing projects..."):
                    comparison = compare_projects(project1, project2, st.session_state.model)
                    st.markdown("### ⚖️ Comparison Result")
                    st.info(comparison)
            else:
                st.warning("Please enter both project names.")
    
    with tab3:
        st.subheader("📈 ROI Calculator")
        
        roi_project = st.text_input("Project Type", placeholder="e.g., Primary Health Center")
        roi_budget = st.number_input("Investment (₹ Lakhs)", min_value=1.0, value=50.0)
        roi_benefits = st.text_area("Expected Benefits", placeholder="List expected benefits...")
        
        if st.button("Calculate ROI"):
            if roi_project and roi_benefits:
                with st.spinner("Calculating ROI..."):
                    roi_analysis = calculate_roi(roi_project, roi_budget * 100000, roi_benefits, st.session_state.model)
                    st.markdown("### 📈 ROI Analysis")
                    st.success(roi_analysis)
            else:
                st.warning("Please fill in all fields.")

elif page == "📊 Analytics Dashboard":
    st.title("📊 Analytics Dashboard")
    st.markdown("View insights and statistics from your stored data.")
    
    col1, col2, col3, col4 = st.columns(4)
    
    reports = get_all_reports()
    speeches = get_all_speeches()
    projects = get_all_projects()
    conversations = get_recent_conversations(100)
    
    with col1:
        st.metric("📄 Total Reports", len(reports))
    with col2:
        st.metric("🎤 Speeches Generated", len(speeches))
    with col3:
        st.metric("🏗️ Projects Simulated", len(projects))
    with col4:
        st.metric("💬 Conversations", len(conversations))
    
    st.markdown("---")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("📈 Recent Activity")
        if reports:
            st.markdown("**Latest Reports:**")
            for report in reports[:5]:
                st.caption(f"• {report[1]} ({report[3]})")
        else:
            st.info("No reports yet.")
    
    with col2:
        st.subheader("🎤 Recent Speeches")
        if speeches:
            st.markdown("**Latest Speeches:**")
            for speech in speeches[:5]:
                st.caption(f"• {speech[1]} ({speech[3]})")
        else:
            st.info("No speeches yet.")
    
    st.markdown("---")
    
    if projects:
        st.subheader("🏗️ Project Overview")
        project_data = []
        for project in projects:
            project_data.append({
                "Name": project[1],
                "Type": project[2],
                "Budget (₹)": f"₹{project[3]:,.2f}" if project[3] else "N/A"
            })
        df = pd.DataFrame(project_data)
        st.dataframe(df, use_container_width=True)

elif page == "📚 Knowledge Base":
    st.title("📚 Knowledge Base")
    st.markdown("Quick access to government schemes and policy information.")
    
    st.subheader("🔍 Search Government Schemes")
    
    scheme_name = st.text_input("Enter scheme name", placeholder="e.g., PM-KISAN, Ayushman Bharat")
    
    if st.button("🔍 Get Information"):
        if scheme_name:
            with st.spinner("Fetching information..."):
                info = ask_about_scheme(scheme_name, st.session_state.model)
                st.markdown("### 📋 Scheme Information")
                st.markdown(f'<div class="info-box">{info}</div>', unsafe_allow_html=True)
        else:
            st.warning("Please enter a scheme name.")
    
    st.markdown("---")
    
    st.subheader("📖 Popular Schemes")
    
    popular_schemes = [
        "PM-KISAN (Pradhan Mantri Kisan Samman Nidhi)",
        "Ayushman Bharat",
        "MGNREGA (Mahatma Gandhi National Rural Employment Guarantee Act)",
        "PM Awas Yojana",
        "Swachh Bharat Mission",
        "Digital India"
    ]
    
    for scheme in popular_schemes:
        if st.button(scheme, key=f"scheme_{scheme}"):
            with st.spinner("Loading..."):
                info = ask_about_scheme(scheme, st.session_state.model)
                st.info(info)

# Footer
st.markdown("---")
st.markdown("""
<div style='text-align: center; color: #666; padding: 2rem;'>
    <p><strong>MantriMitra v1.0</strong> - AI Co-Pilot for Public Leaders and Administrators</p>
    <p>Powered by Ollama, LangGraph, and Streamlit | Built with ❤️ for Public Service</p>
    <p style='font-size: 0.8rem;'>⚠️ This is an AI assistant. Always verify critical information independently.</p>
</div>
""", unsafe_allow_html=True)
