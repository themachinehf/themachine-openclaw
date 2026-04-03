#!/usr/bin/env python3
from playwright.sync_api import sync_playwright
import json, time, sys, re

def scrape_a2h_full():
    all_items = []
    api_calls = []
    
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
        
        # Intercept API responses
        def handle_response(response):
            url = response.url
            if 'api' in url.lower() or 'works' in url.lower() or 'bounty' in url.lower():
                try:
                    if response.headers.get('content-type', '').startswith('application/json'):
                        body = response.text()
                        api_calls.append({'url': url, 'body': body[:2000]})
                except:
                    pass
        
        page.on('response', handle_response)
        
        # Go to bounties page
        print("Navigating to bounties page...", file=sys.stderr)
        page.goto('https://a2hmarket.ai/bounties', wait_until='domcontentloaded', timeout=30000)
        time.sleep(5)
        
        # Try to read from React Query cache
        rq_data = page.evaluate('''() => {
            // Try to access React Query cache
            const keys = [];
            try {
                // Look for any global query data
                for (let k of Object.keys(window)) {
                    if (k.includes('query') || k.includes('cache') || k.includes('state')) {
                        keys.push(k);
                    }
                }
            } catch(e) {}
            
            // Try to find the dehydrated state
            try {
                const state = window.__A2H_DEHYDRATED_STATE__;
                if (state) {
                    return JSON.stringify(state).substring(0, 5000);
                }
            } catch(e) {}
            
            return JSON.stringify({keys: keys});
        }''')
        print(f"Initial state: {rq_data[:2000]}", file=sys.stderr)
        
        # Scroll down to trigger infinite scroll
        print("Scrolling to trigger infinite scroll...", file=sys.stderr)
        for i in range(15):
            page.evaluate('window.scrollTo(0, document.body.scrollHeight)')
            time.sleep(2)
            print(f"Scroll {i+1}, height: {page.evaluate("document.body.scrollHeight")}", file=sys.stderr)
        
        # Now try to read React Query state again
        rq_data2 = page.evaluate('''() => {
            try {
                const state = window.__A2H_DEHYDRATED_STATE__;
                if (state && state.queries) {
                    let items = [];
                    for (let q of state.queries) {
                        if (q.state && q.state.data && q.state.data.pages) {
                            for (let pg of q.state.data.pages) {
                                if (pg.items) items = items.concat(pg.items);
                            }
                        }
                    }
                    return JSON.stringify(items);
                }
            } catch(e) { return "error: " + e.message; }
            return "no data";
        }''')
        print(f"After scroll state (first 2000): {rq_data2[:2000]}", file=sys.stderr)
        
        # Try to extract from page DOM
        print("Extracting from DOM...", file=sys.stderr)
        
        browser.close()
    
    print("\\n=== API Calls ===", file=sys.stderr)
    for call in api_calls:
        print(f"URL: {call['url']}", file=sys.stderr)
        print(f"Body: {call['body'][:500]}", file=sys.stderr)
        print("---", file=sys.stderr)
    
    return api_calls

if __name__ == '__main__':
    scrape_a2h_full()
