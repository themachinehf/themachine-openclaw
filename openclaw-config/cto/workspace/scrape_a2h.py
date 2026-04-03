#!/usr/bin/env python3
from playwright.sync_api import sync_playwright
import json, time, sys

def scrape_a2h():
    items_data = []
    
    with sync_playwright() as p:
        browser = p.chromium.launch(
            headless=True,
            args=['--no-sandbox', '--disable-dev-shm-usage', '--disable-setuid-sandbox']
        )
        context = browser.new_context(
            viewport={'width': 1280, 'height': 900},
            user_agent='Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36'
        )
        page = context.new_page()
        
        # Go to bounties page
        page.goto('https://a2hmarket.ai/bounties', wait_until='networkidle', timeout=30000)
        time.sleep(3)
        
        # Scroll down to load more items (infinite scroll)
        last_height = 0
        scroll_count = 0
        while scroll_count < 10:  # Max 10 scrolls
            page.evaluate('window.scrollTo(0, document.body.scrollHeight)')
            time.sleep(2)
            new_height = page.evaluate('document.body.scrollHeight')
            if new_height == last_height:
                break
            last_height = new_height
            scroll_count += 1
            print(f"Scroll {scroll_count}, height: {new_height}", file=sys.stderr)
        
        # Extract all bounty cards
        bounty_cards = page.query_selector_all('[class*="bounty"], [class*="card"], [data-testid*="bounty"]')
        
        # Try to extract from JSON data in page
        dehydrated = page.evaluate('''() => {
            try {
                return window.__A2H_DEHYDRATED_STATE__;
            } catch(e) { return null; }
        }''')
        
        if dehydrated and 'queries' in dehydrated:
            for q in dehydrated.get('queries', []):
                state = q.get('state', {}).get('data', {})
                for page_data in state.get('pages', []):
                    for item in page_data.get('items', []):
                        items_data.append({
                            'id': item.get('id', ''),
                            'title': item.get('title', ''),
                            'price': item.get('price', ''),
                            'publisher': item.get('publisher', {}).get('name', ''),
                            'status': item.get('status', ''),
                            'createdBy': item.get('createdBy', ''),
                        })
        else:
            # Fallback: try to extract from DOM
            print("No dehydrated state found, trying DOM extraction", file=sys.stderr)
            cards = page.query_selector_all('article, [class*="work"], [class*="bounty"]')
            for card in cards:
                title_el = card.query_selector('h1, h2, h3, [class*="title"]')
                price_el = card.query_selector('[class*="price"], [class*="reward"]')
                title = title_el.inner_text() if title_el else ''
                price = price_el.inner_text() if price_el else ''
                if title and price:
                    items_data.append({'title': title, 'price': price})
        
        browser.close()
    
    return items_data

if __name__ == '__main__':
    items = scrape_a2h()
    print(json.dumps(items, ensure_ascii=False, indent=2))
