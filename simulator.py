import ollama
import json
from database import save_project

def simulate_project_impact(project_name, project_type, budget, location, population, model="llama2"):
    """
    Simulate impact of development projects
    """
    try:
        prompt = f"""Analyze the potential impact of the following development project:

Project Name: {project_name}
Type: {project_type}
Budget: ₹{budget:,.2f}
Location: {location}
Population Affected: {population}

Provide a detailed impact analysis including:

1. EMPLOYMENT IMPACT
   - Direct jobs created
   - Indirect employment opportunities
   - Skill development needs

2. INFRASTRUCTURE DEVELOPMENT
   - Immediate infrastructure improvements
   - Long-term infrastructure benefits
   - Connectivity improvements

3. ECONOMIC IMPACT
   - Local economy boost
   - Business opportunities
   - Revenue generation potential

4. SOCIAL IMPACT
   - Quality of life improvements
   - Access to services
   - Community benefits

5. ENVIRONMENTAL CONSIDERATIONS
   - Environmental impact
   - Sustainability measures
   - Green initiatives

6. TIMELINE
   - Project duration estimate
   - Phased implementation plan

7. RISKS AND CHALLENGES
   - Potential obstacles
   - Mitigation strategies

8. SUCCESS METRICS
   - Key performance indicators
   - Measurement methods

Provide specific numbers and estimates where possible.

Analysis:"""
        
        response = ollama.generate(model=model, prompt=prompt)
        analysis = response['response']
        
        # Parse and structure the analysis
        impact_data = {
            "project_name": project_name,
            "type": project_type,
            "budget": budget,
            "location": location,
            "population": population,
            "analysis": analysis
        }
        
        # Save to database
        save_project(project_name, project_type, budget, impact_data)
        
        return analysis
    
    except Exception as e:
        return f"Error in simulation: {str(e)}"

def compare_projects(project1, project2, model="llama2"):
    """Compare two development projects"""
    try:
        prompt = f"""Compare these two development projects and recommend which one should be prioritized:

Project 1:
{json.dumps(project1, indent=2)}

Project 2:
{json.dumps(project2, indent=2)}

Provide:
1. Comparative analysis
2. Pros and cons of each
3. Recommendation with justification
4. Suggested implementation strategy

Comparison:"""
        
        response = ollama.generate(model=model, prompt=prompt)
        return response['response']
    
    except Exception as e:
        return f"Error: {str(e)}"

def estimate_project_timeline(project_type, budget, complexity="medium", model="llama2"):
    """Estimate project completion timeline"""
    try:
        prompt = f"""Estimate the timeline for completing this project:

Type: {project_type}
Budget: ₹{budget:,.2f}
Complexity: {complexity}

Provide:
1. Total estimated duration
2. Phase-wise breakdown
3. Critical milestones
4. Dependencies
5. Buffer time recommendations

Timeline Estimate:"""
        
        response = ollama.generate(model=model, prompt=prompt)
        return response['response']
    
    except Exception as e:
        return f"Error: {str(e)}"

def analyze_constituency_needs(constituency_data, model="llama2"):
    """Analyze constituency needs and suggest projects"""
    try:
        prompt = f"""Based on the following constituency data, suggest priority development projects:

{constituency_data}

Provide:
1. Top 5 priority areas
2. Suggested projects for each area
3. Estimated budget requirements
4. Expected impact
5. Implementation sequence

Recommendations:"""
        
        response = ollama.generate(model=model, prompt=prompt)
        return response['response']
    
    except Exception as e:
        return f"Error: {str(e)}"

def calculate_roi(project_type, budget, expected_benefits, model="llama2"):
    """Calculate Return on Investment for public projects"""
    try:
        prompt = f"""Calculate the social and economic ROI for this public project:

Project Type: {project_type}
Investment: ₹{budget:,.2f}
Expected Benefits: {expected_benefits}

Analyze:
1. Economic ROI (monetary returns)
2. Social ROI (community benefits)
3. Break-even timeline
4. Long-term value creation
5. Cost-benefit ratio

ROI Analysis:"""
        
        response = ollama.generate(model=model, prompt=prompt)
        return response['response']
    
    except Exception as e:
        return f"Error: {str(e)}"
