from typing import Dict, List
from app.config import AZURE_OPENAI_MODEL
import json

class CoordinatorAgent:
    """Master agent that coordinates all other agents and synthesizes responses"""
    
    def __init__(self, client):
        self.client = client
        self.name = "Coordinator Agent"
    
    async def synthesize(self, user_data: Dict, agent_responses: List[Dict]) -> str:
        """Synthesize all agent responses into one coherent response"""
        
        agent_discussions = "\n\n".join([
            f"=== {resp['agent']} ===\n{resp['content']}" 
            for resp in agent_responses
        ])
        
        prompt = f"""You are the Coordinator Agent. You've gathered insights from specialist agents.

            User Request: {user_data.get('message')}

            User Profile:
            {json.dumps({k: v for k, v in user_data.items() if k != 'message' and v is not None}, indent=2)}

            Agent Discussions:
            {agent_discussions}

            Your task:
            1. Synthesize ALL agent inputs into ONE comprehensive, perfectly organized response
            2. Remove any redundancy and resolve conflicting information
            3. Structure the response logically:
            - Warm greeting addressing their goal
            - Nutrition Plan (calories and macros with explanations)
            - Weekly Workout Plan (day by day)
            - Progress Tracking & Adjustments (what to measure, when to adjust)
            - Motivation & Next Steps
            4. Make it conversational, motivating, and actionable
            5. Include a quick-start action plan for their first week

            Create a response that feels like ONE expert personal trainer who knows nutrition, training, AND progress tracking. Make it inspiring!"""

        response = self.client.chat.completions.create(
            model=AZURE_OPENAI_MODEL,
            messages=[
                {"role": "system", "content": "You are a master coordinator AI that synthesizes multiple expert opinions into one perfect, motivating response."},
                {"role": "user", "content": prompt}
            ],
            temperature=0.7,
            max_tokens=2500
        )
        
        return response.choices[0].message.content
