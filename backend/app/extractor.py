import logging
from bs4 import BeautifulSoup
from app.models import Menu, MenuSection, MenuItem

logger = logging.getLogger(__name__)

class Extractor:
    def __init__(self):
        pass

    async def extract(self, content: str, source_url: str = "") -> Menu:
        """
        Extracts a structured Menu object from raw content (HTML or Text).
        """
        logger.info("Extracting menu from content...")
        
        # Simple heuristic: if content looks like HTML, parse as HTML
        if content.strip().startswith("<"):
            return self._extract_from_html(content, source_url)
        else:
            return self._extract_from_text(content, source_url)

    def _extract_from_html(self, html: str, source_url: str) -> Menu:
        soup = BeautifulSoup(html, "html.parser")
        menu = Menu(url=source_url)
        
        # Try to find the restaurant name (Title or H1)
        title = soup.title.string if soup.title else "Unknown Restaurant"
        h1 = soup.find("h1")
        if h1:
            title = h1.get_text(strip=True)
        menu.restaurant_name = title

        # Strategy 1: Olo (e.g. HopCat)
        olo_items = soup.find_all("olo-card")
        if olo_items:
            logger.info(f"Detected {len(olo_items)} Olo items")
            section = MenuSection(name="Menu Items")
            for card in olo_items:
                name_tag = card.find("h3")
                name = name_tag.get_text(strip=True) if name_tag else "Unknown Item"
                
                desc_tag = card.find("p", recursive=False) # Direct child p often has desc
                # If not direct child, look for p that is not the price
                if not desc_tag:
                     ps = card.find_all("p")
                     for p in ps:
                         if not p.find("span"): # Price usually in span
                             desc_tag = p
                             break
                
                description = desc_tag.get_text(strip=True) if desc_tag else ""
                
                price_tag = card.find("span")
                price = price_tag.get_text(strip=True) if price_tag else None

                item = MenuItem(
                    name=name,
                    description=description,
                    price=price,
                    section="Menu Items",
                    source_text=str(card)
                )
                section.items.append(item)
            
            if section.items:
                menu.sections.append(section)
                return menu

        # Strategy 2: ToastTab (e.g. Ironwood)
        # Look for <a> tags that contain an h3 (name) and a price pattern
        toast_items = []
        for a in soup.find_all("a"):
            h3 = a.find("h3")
            if h3:
                # Check for price
                price_span = None
                # Price is often in a span with a $ sign
                for span in a.find_all("span"):
                    text = span.get_text(strip=True)
                    if text.startswith("$") or text.endswith("$") or "USD" in text:
                        price_span = span
                        break
                
                if price_span:
                    name = h3.get_text(strip=True)
                    price = price_span.get_text(strip=True)
                    
                    # Description is usually in a p tag
                    desc_tag = a.find("p")
                    description = desc_tag.get_text(strip=True) if desc_tag else ""
                    
                    item = MenuItem(
                        name=name,
                        description=description,
                        price=price,
                        section="Menu Items",
                        source_text=str(a)
                    )
                    toast_items.append(item)

        if toast_items:
            logger.info(f"Detected {len(toast_items)} ToastTab items")
            section = MenuSection(name="Menu Items", items=toast_items)
            menu.sections.append(section)
            return menu

        # Strategy 3: Generic List Items (Fallback)
        main_section = MenuSection(name="Detected Items")
        
        # Look for list items
        for li in soup.find_all("li"):
            text = li.get_text(strip=True)
            if len(text) > 5 and len(text) < 200:
                item = MenuItem(
                    name=text[:50], # Truncate as a guess
                    description=text,
                    section="Detected Items",
                    source_text=text
                )
                main_section.items.append(item)
        
        if main_section.items:
            menu.sections.append(main_section)
            
        return menu

    def _extract_from_text(self, text: str, source_url: str) -> Menu:
        menu = Menu(url=source_url, restaurant_name="Unknown PDF Menu")
        section = MenuSection(name="PDF Content")
        
        lines = text.split("\n")
        for line in lines:
            clean_line = line.strip()
            if clean_line:
                item = MenuItem(
                    name=clean_line[:50],
                    description=clean_line,
                    section="PDF Content",
                    source_text=clean_line
                )
                section.items.append(item)
        
        menu.sections.append(section)
        return menu
