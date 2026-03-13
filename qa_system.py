import ollama
from database import get_all_reports, get_report_by_id, save_conversation
from utils import detect_language, translate_text_bhashini

def answer_question(question, model="llama2", use_context=True):
    """
    Answer questions using stored documents as context
    Supports Tamil and English
    """
    try:
        # Detect language
        lang = detect_language(question)
        
        # Get context from stored reports
        context = ""
        if use_context:
            reports = get_all_reports()
            if reports:
                # Get latest 3 reports for context
                for report in reports[:3]:
                    report_data = get_report_by_id(report[0])
                    if report_data:
                        context += f"\n\nDocument: {report_data[1]}\n{report_data[2][:1000]}"
        
        # Build prompt
        if context:
            prompt = f"""You are MantriMitra, an AI assistant for government leaders and administrators.

Context from stored documents:
{context}

Question: {question}

Provide a clear, accurate answer based on the context. If the context doesn't contain relevant information, provide a general answer based on your knowledge of government administration and public policy.

Answer:"""
        else:
            prompt = f"""You are MantriMitra, an AI assistant for government leaders and administrators.

Question: {question}

Provide a clear, helpful answer related to government administration, public policy, or constituency management.

Answer:"""
        
        # Generate answer
        response = ollama.generate(model=model, prompt=prompt)
        answer = response['response']
        
        # Save conversation
        save_conversation(question, answer, lang)
        
        return answer, lang
    
    except Exception as e:
        return f"Error answering question: {str(e)}", "en"

def answer_with_sources(question, model="llama2"):
    """Answer question and cite sources"""
    try:
        reports = get_all_reports()
        sources = []
        context_parts = []
        
        for report in reports[:5]:
            report_data = get_report_by_id(report[0])
            if report_data:
                context_parts.append(f"[Source {report[0]}: {report_data[1]}]\n{report_data[2][:800]}")
                sources.append(f"Report ID {report[0]}: {report_data[1]}")
        
        context = "\n\n".join(context_parts)
        
        prompt = f"""Based on the following documents, answer the question and cite which source(s) you used.

{context}

Question: {question}

Answer with citations:"""
        
        response = ollama.generate(model=model, prompt=prompt)
        
        return {
            "answer": response['response'],
            "sources": sources
        }
    
    except Exception as e:
        return {
            "answer": f"Error: {str(e)}",
            "sources": []
        }

def ask_about_scheme(scheme_name, model="llama2"):
    """Get information about government schemes"""
    try:
        prompt = f"""Provide detailed information about the government scheme: {scheme_name}

Include:
1. Objective
2. Beneficiaries
3. Key features
4. Implementation process
5. Expected outcomes

Information:"""
        
        response = ollama.generate(model=model, prompt=prompt)
        return response['response']
    
    except Exception as e:
        return f"Error: {str(e)}"
