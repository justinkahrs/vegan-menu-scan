import asyncio
import logging
from app.ingestor import Ingestor
from app.extractor import Extractor

# Configure logging
logging.basicConfig(level=logging.INFO)

async def verify_url(url):
    print(f"\n--- Verifying {url} ---")
    try:
        ingestor = Ingestor()
        content = await ingestor.ingest(url)
        print(f"Ingested content length: {len(content)}")
        
        # Save content to file for debug
        filename = f"debug_{url.split('//')[1].split('/')[0]}.html"
        with open(filename, "w") as f:
            f.write(content)
        print(f"Saved HTML to {filename}")
        
        extractor = Extractor()
        menu = await extractor.extract(content, source_url=url)
        
        print(f"Restaurant Name: {menu.restaurant_name}")
        total_items = sum(len(s.items) for s in menu.sections)
        print(f"Total Items Found: {total_items}")
        
        if total_items > 0:
            print("Sample Items:")
            for item in menu.sections[0].items[:3]:
                print(f"- {item.name} ({item.price}): {item.description[:50]}...")
        else:
            print("!!! NO ITEMS FOUND !!!")
            
    except Exception as e:
        print(f"Error: {e}")

async def main():
    urls = [
        "https://order.hopcat.com/menu/stellas-lounge",
        "https://order.toasttab.com/online/ironwood-bar-grill-2501-wilson-ave-nw"
    ]
    
    for url in urls:
        await verify_url(url)

if __name__ == "__main__":
    asyncio.run(main())
