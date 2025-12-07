from typing import Dict, List
from app.config import AZURE_OPENAI_MODEL
import json

class ProgressAnalystAgent:
    """Agent specialized in analyzing progress and making adjustments"""
    
    def __init__(self, client):
        self.client = client
        self.name = "Progress Analyst Agent"
    
    async def analyze(self, user_data: Dict, conversation_history: List[Dict]) -> str:
        """Analyze progress and suggest adjustments"""
        
        context = "\n".join([f"{msg['agent']}: {msg['content']}" for msg in conversation_history])
        
        has_progress = user_data.get('current_weight_progress') or user_data.get('weeks_into_plan')
        
        prompt = f"""You are a Progress Analyst Agent in a multi-agent fitness system.

            User Request: {user_data.get('message')}

            User Data:
            {json.dumps({k: v for k, v in user_data.items() if k != 'message' and v is not None}, indent=2)}

            Previous agent discussions:
            {context}

            Your tasks:
            {'1. Analyze progress: Compare starting weight (' + str(user_data.get('weight')) + 'kg) vs current weight (' + str(user_data.get('current_weight_progress')) + 'kg)' if has_progress else '1. Since this is a new plan, provide guidance on what metrics to track'}
            2. Evaluate if current nutrition and training are effective
            3. Suggest any needed adjustments to macros or training intensity
            4. Provide realistic expectations for the next 4-8 weeks
            5. Give motivational feedback and accountability tips
            6. Set up alerts: when to adjust plan, rest days importance, recovery signs

            Be encouraging but honest about progress and what's working."""

        response = self.client.chat.completions.create(
            model=AZURE_OPENAI_MODEL,
            messages=[
                {"role": "system", "content": "You are an expert progress analyst AI agent collaborating with other fitness agents."},
                {"role": "user", "content": prompt}
            ],
            temperature=0.7,
            max_tokens=1000
        )
        
        return response.choices[0].message.content