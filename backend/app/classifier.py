import os
import logging
from typing import Dict, Any
from openai import AsyncOpenAI
from app.models import MenuItem, VeganStatus

logger = logging.getLogger(__name__)

class Classifier:
    def __init__(self):
        self.api_key = os.getenv("OPENAI_API_KEY")
        if not self.api_key:
            logger.warning("OPENAI_API_KEY not found. LLM classification will fail.")
        self.client = AsyncOpenAI(api_key=self.api_key)

    async def classify_item(self, item: MenuItem) -> MenuItem:
        """
        Classifies a single menu item using LLM.
        """
        if not self.api_key:
            item.explanation = "LLM not configured."
            return item

        prompt = self._build_prompt(item)
        
        try:
            response = await self.client.chat.completions.create(
                model="gpt-3.5-turbo", # Or gpt-4
                messages=[
                    {"role": "system", "content": "You are an expert vegan food analyst. Analyze the menu item and determine if it is vegan, can be made vegan, or not vegan. Return JSON."},
                    {"role": "user", "content": prompt}
                ],
                temperature=0.0,
                response_format={"type": "json_object"}
            )
            
            result_json = response.choices[0].message.content
            # In a real implementation, we would parse the JSON and update the item
            # For now, we'll just store the raw result in explanation to avoid complex parsing logic in this snippet
            import json
            data = json.loads(result_json)
            
            item.vegan_status = VeganStatus(data.get("status", "AMBIGUOUS"))
            item.explanation = data.get("explanation", "No explanation provided.")
            item.modifications = data.get("modifications", [])
            item.confidence_score = data.get("confidence", 0.0)
            
        except Exception as e:
            logger.error(f"Error classifying item {item.name}: {e}")
            item.explanation = f"Classification error: {e}"
            
        return item

    def _build_prompt(self, item: MenuItem) -> str:
        return f"""
        Analyze the following menu item for vegan suitability:
        Name: {item.name}
        Description: {item.description}
        
        Output a JSON object with the following keys:
        - status: One of "VEGAN", "MODIFIABLE", "NOT_VEGAN", "AMBIGUOUS"
        - explanation: A short explanation of why.
        - modifications: A list of strings describing how to make it vegan (if status is MODIFIABLE).
        - confidence: A float between 0.0 and 1.0.
        """
