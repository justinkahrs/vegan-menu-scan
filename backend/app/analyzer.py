import logging
import datetime
from app.models import Menu, AnalysisResult, VeganStatus
from app.classifier import Classifier
from app.rules import RulesEngine

logger = logging.getLogger(__name__)

class Analyzer:
    def __init__(self):
        self.classifier = Classifier()
        self.rules_engine = RulesEngine()

    async def analyze(self, menu: Menu) -> AnalysisResult:
        """
        Analyzes a Menu object and returns an AnalysisResult.
        """
        logger.info(f"Analyzing menu for {menu.restaurant_name}")
        
        total_items = 0
        vegan_count = 0
        modifiable_count = 0
        ambiguous_count = 0
        not_vegan_count = 0

        for section in menu.sections:
            for item in section.items:
                total_items += 1
                
                # 1. Apply Rules
                item = self.rules_engine.apply_rules(item)
                
                # 2. If not definitive, use LLM
                if item.vegan_status == VeganStatus.AMBIGUOUS:
                    item = await self.classifier.classify_item(item)
                
                # Update counts
                if item.vegan_status == VeganStatus.VEGAN:
                    vegan_count += 1
                elif item.vegan_status == VeganStatus.MODIFIABLE:
                    modifiable_count += 1
                elif item.vegan_status == VeganStatus.AMBIGUOUS:
                    ambiguous_count += 1
                else:
                    not_vegan_count += 1

        summary = {
            "total_items": total_items,
            "vegan_items": vegan_count,
            "modifiable_items": modifiable_count,
            "ambiguous_items": ambiguous_count,
            "not_vegan_items": not_vegan_count
        }
        
        return AnalysisResult(
            menu=menu,
            summary=summary,
            timestamp=datetime.datetime.now().isoformat()
        )
