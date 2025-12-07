from typing import Dict, List, Tuple
from app.agents.nutritionist import NutritionistAgent
from app.agents.trainer import TrainerAgent
from app.agents.analyst import ProgressAnalystAgent
from app.agents.coordinator import CoordinatorAgent

class FitnessAgentSystem:
    """Orchestrates multiple AI agents working together"""
    
    def __init__(self, client):
        self.nutritionist = NutritionistAgent(client)
        self.trainer = TrainerAgent(client)
        self.analyst = ProgressAnalystAgent(client)
        self.coordinator = CoordinatorAgent(client)
    
    async def process_request(self, user_data: Dict) -> Tuple[str, List[Dict]]:
        """Run all agents and synthesize their responses"""
        
        conversation_history = []
        
        # Step 1: Nutritionist analyzes first
        print(f"🥗 {self.nutritionist.name} is analyzing...")
        nutrition_response = await self.nutritionist.analyze(user_data, conversation_history)
        conversation_history.append({
            "agent": self.nutritionist.name,
            "content": nutrition_response
        })
        
        # Step 2: Trainer creates workout plan based on nutrition
        print(f"💪 {self.trainer.name} is creating workout plan...")
        trainer_response = await self.trainer.analyze(user_data, conversation_history)
        conversation_history.append({
            "agent": self.trainer.name,
            "content": trainer_response
        })
        
        # Step 3: Analyst reviews and makes recommendations
        print(f"📊 {self.analyst.name} is analyzing progress strategy...")
        analyst_response = await self.analyst.analyze(user_data, conversation_history)
        conversation_history.append({
            "agent": self.analyst.name,
            "content": analyst_response
        })
        
        # Step 4: Coordinator synthesizes everything
        print(f"🎯 {self.coordinator.name} is synthesizing final response...")
        final_response = await self.coordinator.synthesize(user_data, conversation_history)
        
        return final_response, conversation_history
