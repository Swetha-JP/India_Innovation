import ollama

def generate_demo_response(prompt):
    """Generate demo response when model is not available"""
    return """**DEMO MODE - AI Model Not Installed**

This is a sample response. To get real AI-powered responses:

1. Open PowerShell
2. Run: cd C:\\Users\\jpswe\\AppData\\Local\\Programs\\Ollama
3. Run: .\\ollama.exe pull tinyllama
4. Wait 2-3 minutes for download
5. Refresh this page

**Sample Response for your query:**
Based on government best practices, here are key recommendations:
- Prioritize citizen welfare and transparency
- Ensure efficient resource allocation
- Maintain regular communication with constituents
- Focus on sustainable development
- Implement data-driven decision making

*Install the AI model to get personalized, context-aware responses.*"""

def summarize_document(text, model="llama2"):
    """Summarize a document using Ollama LLM"""
    try:
        from utils import chunk_text
        
        # Try to use Ollama
        if len(text) > 4000:
            chunks = chunk_text(text, chunk_size=3000)
            summaries = []
            
            for i, chunk in enumerate(chunks[:3]):
                prompt = f"""Summarize the following government report section in bullet points:

{chunk}

Provide a concise summary with key points:"""
                
                response = ollama.generate(model=model, prompt=prompt)
                summaries.append(response['response'])
            
            combined = "\n\n".join(summaries)
            
            final_prompt = f"""Combine these summaries into one coherent executive summary:

{combined}

Provide a final summary with:
- Main objectives
- Key findings
- Important statistics
- Recommendations"""
            
            final_response = ollama.generate(model=model, prompt=final_prompt)
            return final_response['response']
        else:
            prompt = f"""Summarize the following government report:

{text}

Provide a structured summary with:
- Main objectives
- Key findings
- Important statistics
- Recommendations"""
            
            response = ollama.generate(model=model, prompt=prompt)
            return response['response']
    
    except Exception as e:
        # Demo mode fallback
        return f"""{generate_demo_response("summarize document")}

**Document Preview:**
{text[:500]}...

**Key Points Identified:**
• Document contains important government information
• Multiple sections covering various topics
• Requires detailed analysis for full understanding

*Install AI model for complete summarization.*"""

def extract_key_points(text, model="llama2", num_points=5):
    """Extract key points from document"""
    try:
        prompt = f"""Extract the {num_points} most important points from this document:

{text[:3000]}

List them as numbered points:"""
        
        response = ollama.generate(model=model, prompt=prompt)
        return response['response']
    
    except Exception as e:
        return f"""{generate_demo_response("extract key points")}

**Sample Key Points:**
1. Primary objective of the document
2. Major findings and conclusions
3. Statistical data and metrics
4. Recommendations for action
5. Implementation timeline

*Install AI model for accurate extraction.*"""

def generate_executive_summary(text, model="llama2"):
    """Generate executive summary for leaders"""
    try:
        prompt = f"""As an AI assistant for government leaders, create a brief executive summary of this report:

{text[:3000]}

Format:
**Overview:** (2-3 sentences)
**Critical Points:** (3-4 bullet points)
**Action Items:** (2-3 recommendations)"""
        
        response = ollama.generate(model=model, prompt=prompt)
        return response['response']
    
    except Exception as e:
        return f"""{generate_demo_response("executive summary")}

**Executive Summary:**

**Overview:** This document presents important government information requiring leadership attention. The content covers multiple strategic areas with actionable insights.

**Critical Points:**
• Strategic initiatives outlined for implementation
• Resource allocation requirements identified
• Stakeholder engagement necessary
• Timeline considerations for execution

**Action Items:**
• Review detailed recommendations
• Allocate necessary resources
• Engage with relevant stakeholders

*Install AI model for personalized summaries.*"""
