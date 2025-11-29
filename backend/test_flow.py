import asyncio
import os
# from app.ingestor import Ingestor
from app.extractor import Extractor
from app.analyzer import Analyzer
from app.reporter import Reporter

async def main():
    # Mock URL or use a real one if internet is available
    # For this test, we'll mock the ingestion part by manually creating content
    
    print("Testing Vegan Menu Analyzer Flow...")
    
    # 1. Mock Ingestion
    print("1. Ingesting (Mock)...")
    html_content = """
    <html>
        <head><title>Test Vegan Restaurant</title></head>
        <body>
            <h1>The Green Leaf</h1>
            <ul>
                <li>Tofu Stir Fry - Delicious tofu with veggies.</li>
                <li>Beef Burger - 100% Angus beef.</li>
                <li>Caesar Salad - Romaine, croutons, parmesan.</li>
                <li>Vegan Chocolate Cake - Made with avocado.</li>
            </ul>
        </body>
    </html>
    """
    
    # 2. Extract
    print("2. Extracting...")
    extractor = Extractor()
    menu = await extractor.extract(html_content, source_url="http://test.com")
    print(f"Extracted {len(menu.sections[0].items)} items.")
    
    # 3. Analyze
    print("3. Analyzing...")
    # Set dummy key to avoid warning if not set, though classifier handles it
    if "OPENAI_API_KEY" not in os.environ:
        print("Note: OPENAI_API_KEY not set. LLM will be skipped.")
    
    analyzer = Analyzer()
    result = await analyzer.analyze(menu)
    
    # 4. Report
    print("4. Reporting...")
    reporter = Reporter()
    print("JSON Summary:", result.summary)
    
    html_report = reporter.generate_html_report(result)
    print(f"Generated HTML report of length {len(html_report)}")
    
    # Check results
    items = result.menu.sections[0].items
    for item in items:
        print(f"- {item.name}: {item.vegan_status} ({item.explanation})")

if __name__ == "__main__":
    asyncio.run(main())
