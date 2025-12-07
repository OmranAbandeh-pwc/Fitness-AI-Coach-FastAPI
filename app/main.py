from fastapi import FastAPI, HTTPException
from datetime import datetime
from app.config import get_openai_client
from app.models import FitnessRequest
from app.agents.system import FitnessAgentSystem

# Initialize FastAPI
app = FastAPI(title="Agentic Fitness Trainer API")

# Initialize Azure OpenAI client
client = get_openai_client()

# Initialize agent system
agent_system = FitnessAgentSystem(client)

@app.get("/")
async def root():
    return {
        "message": "Agentic Fitness Trainer API - No login required!",
        "description": "Multiple AI agents collaborate to provide comprehensive fitness guidance for anyone",
        "agents": [
            "🥗 Nutritionist Agent - Calculates macros and nutrition plans",
            "💪 Trainer Agent - Creates personalized workout plans",
            "📊 Progress Analyst Agent - Tracks and provides adjustment strategies",
            "🎯 Coordinator Agent - Synthesizes all insights into one perfect response"
        ],
        "usage": "POST to /fitness-coach with your fitness goals and info"
    }

@app.post("/fitness-coach")
async def fitness_coach(request: FitnessRequest):
    """
    Single endpoint where AI agents collaborate to provide comprehensive fitness guidance.
    """
    
    # Prepare user data
    user_data = {
        "message": request.message,
        "age": request.age,
        "weight": request.weight,
        "height": request.height,
        "gender": request.gender,
        "goal": request.goal,
        "activity_level": request.activity_level,
        "current_weight_progress": request.current_weight_progress,
        "weeks_into_plan": request.weeks_into_plan
    }
    
    # Run multi-agent system
    try:
        final_response, agent_discussions = await agent_system.process_request(user_data)
        
        return {
            "response": final_response,
            "timestamp": datetime.now().isoformat(),
            "agents_consulted": [
                "🥗 Nutritionist Agent",
                "💪 Trainer Agent", 
                "📊 Progress Analyst Agent",
                "🎯 Coordinator Agent"
            ],
            "tip": "Save this response! Come back in 1-2 weeks with your progress for adjustments."
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error processing request: {str(e)}")

@app.get("/health")
async def health_check():
    """Simple health check endpoint"""
    return {"status": "healthy", "timestamp": datetime.now().isoformat()}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)