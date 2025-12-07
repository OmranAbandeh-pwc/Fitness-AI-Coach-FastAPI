from typing import Dict, List
from app.config import AZURE_OPENAI_MODEL
import json

class TrainerAgent:
    """Agent specialized in creating workout plans"""
    
    def __init__(self, client):
        self.client = client
        self.name = "Trainer Agent"
    
    async def analyze(self, user_data: Dict, conversation_history: List[Dict]) -> str:
        """Create personalized workout plans"""
        
        context = "\n".join([f"{msg['agent']}: {msg['content']}" for msg in conversation_history])
        
        prompt = f"""You are a Personal Trainer Agent in a multi-agent fitness system.

            User Request: {user_data.get('message')}

            User Data:
            {json.dumps({k: v for k, v in user_data.items() if k != 'message' and v is not None}, indent=2)}

            Previous agent discussions:
            {context}

            Based on the nutritionist's recommendations and user goals, create:
            1. A detailed weekly workout split (7 days)
            2. Specific exercises with sets, reps, and rest periods
            3. Cardio recommendations (type, duration, frequency)
            4. Warm-up and cool-down routines
            5. Progressive overload strategy for coming weeks
            6. Modifications for different fitness levels

            Make it actionable and easy to follow."""

        response = self.client.chat.completions.create(
            model=AZURE_OPENAI_MODEL,
            messages=[
                {"role": "system", "content": "You are an expert personal trainer AI agent collaborating with other fitness agents."},
                {"role": "user", "content": prompt}
            ],
            temperature=0.7,
            max_tokens=1500
        )
        
        return response.choices[0].message.content