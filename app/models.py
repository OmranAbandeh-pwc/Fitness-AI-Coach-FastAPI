from pydantic import BaseModel
from typing import Optional

class FitnessRequest(BaseModel):
    message: str
    age: Optional[int] = None
    weight: Optional[float] = None  # in kg
    height: Optional[float] = None  # in cm
    gender: Optional[str] = None
    goal: Optional[str] = None  # "weight_loss", "muscle_gain", "maintenance", "general_fitness"
    activity_level: Optional[str] = None  # "sedentary", "light", "moderate", "active", "very_active"
    current_weight_progress: Optional[float] = None  # for progress tracking
    weeks_into_plan: Optional[int] = None  # for progress tracking
