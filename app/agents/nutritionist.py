from typing import Dict, List
from app.config import AZURE_OPENAI_MODEL
import json

class NutritionistAgent:
    """Agent specialized in calculating macros and nutrition advice"""
    
    def __init__(self, client):
        self.client = client
        self.name = "Nutritionist Agent"
    
    async def analyze(self, user_data: Dict, conversation_history: List[Dict]) -> str:
        """Calculate macros and provide nutrition guidance"""
        
        context = "\n".join([f"{msg['agent']}: {msg['content']}" for msg in conversation_history])
        
        prompt = f"""You are a Nutritionist Agent in a multi-agent fitness system. 

            User Request: {user_data.get('message')}

            User Data:
            {json.dumps({k: v for k, v in user_data.items() if k != 'message' and v is not None}, indent=2)}

            Previous agent discussions:
            {context if context else "None - this is the first analysis"}

            Your tasks:
            1. Calculate daily caloric needs (BMR using Mifflin-St Jeor equation and TDEE)
            2. Determine optimal macro breakdown (protein, carbs, fats) based on their goal
            3. Provide specific nutritional recommendations
            4. Suggest meal timing if relevant
            5. Address any nutrition questions from their message

            Be specific with numbers and calculations. Show your work."""

        response = self.client.chat.completions.create(
            model=AZURE_OPENAI_MODEL,
            messages=[
                {"role": "system", "content": "You are an expert nutritionist AI agent collaborating with other fitness agents."},
                {"role": "user", "content": prompt}
            ],
            temperature=0.7,
            max_tokens=1000
        )
        
        return response.choices[0].message.content