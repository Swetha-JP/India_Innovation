import ollama
from database import save_speech

def generate_speech(topic, language="en", tone="formal", duration="5 minutes", model="llama2"):
    """
    Generate political speech or official response
    """
    try:
        tone_map = {
            "formal": "formal and official",
            "inspirational": "inspirational and motivating",
            "conversational": "conversational and relatable"
        }
        
        tone_desc = tone_map.get(tone, "formal and official")
        
        prompt = f"""Generate a {duration} political speech for a government leader on the topic: {topic}

Requirements:
- Tone: {tone_desc}
- Language style: {language}
- Include: Introduction, main points, examples, and conclusion
- Make it suitable for public address
- Include references to public welfare and development

Speech:"""
        
        response = ollama.generate(model=model, prompt=prompt)
        speech_content = response['response']
        
        # Save to database
        save_speech(topic, speech_content, language)
        
        return speech_content
    
    except Exception as e:
        return f"Error generating speech: {str(e)}"

def generate_official_response(situation, model="llama2"):
    """Generate official response to a situation or query"""
    try:
        prompt = f"""As a government official, draft an official response to the following situation:

{situation}

The response should be:
- Professional and diplomatic
- Clear and concise
- Address key concerns
- Provide reassurance where appropriate

Official Response:"""
        
        response = ollama.generate(model=model, prompt=prompt)
        return response['response']
    
    except Exception as e:
        return f"Error: {str(e)}"

def check_ideology_alignment(speech_text, policy_document="", model="llama2"):
    """
    Check if speech aligns with government policy or manifesto
    """
    try:
        if policy_document:
            prompt = f"""Analyze if the following speech aligns with the stated government policy.

Government Policy/Manifesto:
{policy_document}

Speech to analyze:
{speech_text}

Provide:
1. Alignment Score (0-100%)
2. Aligned points
3. Potential conflicts
4. Suggestions for improvement

Analysis:"""
        else:
            prompt = f"""Analyze the following speech for:
1. Consistency in messaging
2. Alignment with general public welfare principles
3. Potential controversial statements
4. Overall tone and appropriateness

Speech:
{speech_text}

Analysis:"""
        
        response = ollama.generate(model=model, prompt=prompt)
        return response['response']
    
    except Exception as e:
        return f"Error in alignment check: {str(e)}"

def generate_press_release(event, key_points, model="llama2"):
    """Generate press release"""
    try:
        points_text = "\n".join([f"- {point}" for point in key_points])
        
        prompt = f"""Write a professional press release for:

Event: {event}

Key Points:
{points_text}

Format as a standard press release with headline, dateline, body, and boilerplate.

Press Release:"""
        
        response = ollama.generate(model=model, prompt=prompt)
        return response['response']
    
    except Exception as e:
        return f"Error: {str(e)}"

def generate_social_media_post(topic, platform="twitter", model="llama2"):
    """Generate social media content"""
    try:
        char_limits = {
            "twitter": "280 characters",
            "facebook": "500 characters",
            "instagram": "300 characters with hashtags"
        }
        
        limit = char_limits.get(platform, "280 characters")
        
        prompt = f"""Create a {platform} post about: {topic}

Requirements:
- Maximum length: {limit}
- Engaging and appropriate for government communication
- Include relevant hashtags if applicable

Post:"""
        
        response = ollama.generate(model=model, prompt=prompt)
        return response['response']
    
    except Exception as e:
        return f"Error: {str(e)}"
