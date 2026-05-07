import re
import os

html_ticker = """
<!-- ══════════════ FINANCIAL TICKER ══════════════ -->
<style>
  .financial-ticker-container {
    position: fixed;
    bottom: 0;
    left: 0;
    width: 100vw;
    height: 35px;
    background: rgba(7, 16, 28, 0.95);
    backdrop-filter: blur(10px);
    -webkit-backdrop-filter: blur(10px);
    border-top: 1px solid rgba(255,255,255,0.05);
    z-index: 999999;
    display: flex;
    align-items: center;
    overflow: hidden;
    font-family: 'Space Grotesk', sans-serif;
    font-size: 0.8rem;
    color: #94A3B8;
  }
  
  .ticker-track {
    display: flex;
    white-space: nowrap;
    animation: tickerScroll 40s linear infinite;
  }

  .ticker-track:hover {
    animation-play-state: paused;
  }
  
  @keyframes tickerScroll {
    0% { transform: translateX(0); }
    100% { transform: translateX(-50%); }
  }
  
  .ticker-item {
    display: inline-flex;
    align-items: center;
    gap: 8px;
    padding: 0 30px;
    border-right: 1px solid rgba(255,255,255,0.1);
  }
  
  .ticker-label {
    font-weight: 600;
    color: #E2E8F0;
    letter-spacing: 1px;
  }
  
  .ticker-up {
    color: #10B981;
    font-weight: 500;
  }
  
  .ticker-down {
    color: #EF4444;
    font-weight: 500;
  }
  
  .ticker-premium {
    color: #3B82F6;
    font-weight: 700;
  }
</style>

<div class="financial-ticker-container">
  <div class="ticker-track">
    <!-- Set 1 -->
    <div class="ticker-item"><span class="ticker-label">S&P 500</span> <span class="ticker-up">5 123.41 (+1.2%) ▲</span></div>
    <div class="ticker-item"><span class="ticker-label">NASDAQ</span> <span class="ticker-up">16 231.11 (+1.5%) ▲</span></div>
    <div class="ticker-item"><span class="ticker-label">EUR/CHF</span> <span class="ticker-down">0.9452 (-0.1%) ▼</span></div>
    <div class="ticker-item"><span class="ticker-label">GOLD</span> <span class="ticker-up">$2 341.50 (+0.8%) ▲</span></div>
    <div class="ticker-item"><span class="ticker-label">BTC/USD</span> <span class="ticker-up">$64 210 (+2.1%) ▲</span></div>
    <div class="ticker-item"><span class="ticker-label">ALPHA MAGNUM FUND</span> <span class="ticker-premium">€1 245.50 (+3.4%) ▲</span></div>
    
    <!-- Set 2 (Duplicated for seamless infinite scroll) -->
    <div class="ticker-item"><span class="ticker-label">S&P 500</span> <span class="ticker-up">5 123.41 (+1.2%) ▲</span></div>
    <div class="ticker-item"><span class="ticker-label">NASDAQ</span> <span class="ticker-up">16 231.11 (+1.5%) ▲</span></div>
    <div class="ticker-item"><span class="ticker-label">EUR/CHF</span> <span class="ticker-down">0.9452 (-0.1%) ▼</span></div>
    <div class="ticker-item"><span class="ticker-label">GOLD</span> <span class="ticker-up">$2 341.50 (+0.8%) ▲</span></div>
    <div class="ticker-item"><span class="ticker-label">BTC/USD</span> <span class="ticker-up">$64 210 (+2.1%) ▲</span></div>
    <div class="ticker-item"><span class="ticker-label">ALPHA MAGNUM FUND</span> <span class="ticker-premium">€1 245.50 (+3.4%) ▲</span></div>
  </div>
</div>
"""

# Apply to all html pages
for root, dirs, files in os.walk('.'):
    for f in files:
        if f.endswith('.html'):
            path = os.path.join(root, f)
            try:
                with open(path, 'r', encoding='utf-8') as file:
                    content = file.read()
                
                # Check if ticker already exists
                if 'financial-ticker-container' in content:
                    continue
                
                # Insert right before </body>
                if '</body>' in content:
                    content = re.sub(r'(</body>)', html_ticker + r'\n\1', content, flags=re.IGNORECASE)
                
                with open(path, 'w', encoding='utf-8') as file:
                    file.write(content)
                print(f'Added ticker to {path}')
            except Exception as e:
                print(f'Error on {path}: {e}')
