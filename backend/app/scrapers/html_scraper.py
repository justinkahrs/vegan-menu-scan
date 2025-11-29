from playwright.async_api import async_playwright
import logging

logger = logging.getLogger(__name__)

class HTMLScraper:
    def __init__(self):
        pass

    async def scrape(self, url: str) -> str:
        """
        Scrapes the HTML content from the given URL using Playwright.
        """
        logger.info(f"Scraping URL: {url}")
        async with async_playwright() as p:
            browser = await p.chromium.launch(headless=True)
            page = await browser.new_page()
            try:
                # 'networkidle' is too strict for some sites, use 'domcontentloaded'
                # We can wait for a specific selector if we knew it, but generic scraping is hard.
                try:
                    await page.goto(url, wait_until="domcontentloaded", timeout=30000)
                except Exception as e:
                    logger.warning(f"Timeout loading {url}, proceeding with available content: {e}")

                # Scroll to bottom to trigger lazy loading
                await self._auto_scroll(page)
                content = await page.content()
                return content
            except Exception as e:
                logger.error(f"Error scraping {url}: {e}")
                raise
            finally:
                await browser.close()

    async def _auto_scroll(self, page):
        """
        Scrolls down the page to trigger lazy loading.
        """
        await page.evaluate(
            """
            async () => {
                await new Promise((resolve) => {
                    var totalHeight = 0;
                    var distance = 100;
                    var timer = setInterval(() => {
                        var scrollHeight = document.body.scrollHeight;
                        window.scrollBy(0, distance);
                        totalHeight += distance;

                        if(totalHeight >= scrollHeight - window.innerHeight){
                            clearInterval(timer);
                            resolve();
                        }
                    }, 100);
                });
            }
            """
        )
