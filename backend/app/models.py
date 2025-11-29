from typing import List, Optional, Dict, Any
from pydantic import BaseModel, Field
from enum import Enum

class VeganStatus(str, Enum):
    VEGAN = "VEGAN"
    MODIFIABLE = "MODIFIABLE"
    NOT_VEGAN = "NOT_VEGAN"
    AMBIGUOUS = "AMBIGUOUS"

class MenuItem(BaseModel):
    name: str
    description: Optional[str] = None
    price: Optional[str] = None
    section: str
    original_labels: List[str] = []
    vegan_status: VeganStatus = VeganStatus.AMBIGUOUS
    confidence_score: float = 0.0
    explanation: Optional[str] = None
    modifications: Optional[List[str]] = None
    source_text: Optional[str] = None

class MenuSection(BaseModel):
    name: str
    description: Optional[str] = None
    items: List[MenuItem] = []

class Menu(BaseModel):
    restaurant_name: Optional[str] = None
    url: Optional[str] = None
    sections: List[MenuSection] = []
    metadata: Dict[str, Any] = {}

class AnalysisResult(BaseModel):
    menu: Menu
    summary: Dict[str, Any]
    timestamp: str
