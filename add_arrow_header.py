with open('notre-equipe.html', 'r', encoding='utf-8') as f:
    c = f.read()

arrow_header = '''
<!-- PREMIUM BACK ARROW HEADER -->
<section style="background: #F8FAFC; padding: 120px 5vw 20px; position: relative;">
  <div style="max-width: 1400px; margin: 0 auto; position: relative;">
    <a href="index.html" style="display: inline-flex; align-items: center; gap: 10px; color: #C5A059; text-decoration: none; font-family: 'Plus Jakarta Sans', sans-serif; font-size: 0.85rem; font-weight: 800; letter-spacing: 2px; text-transform: uppercase; transition: all 0.3s ease;" onmouseover="this.style.transform='translateX(-5px)'; this.style.color='#07101C';" onmouseout="this.style.transform='translateX(0)'; this.style.color='#C5A059';">
      <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><line x1="19" y1="12" x2="5" y2="12"></line><polyline points="12 19 5 12 12 5"></polyline></svg>
      Retour à l'accueil
    </a>
  </div>
</section>
'''

# Find where to insert it. It should be right after </header>
if 'PREMIUM BACK ARROW HEADER' not in c:
    c = c.replace('</header>', '</header>\n' + arrow_header)

# Add reveal-up to team cards!
c = c.replace('class="team-card"', 'class="team-card reveal-up"')
c = c.replace('class="team-header"', 'class="team-header reveal-up"')

with open('notre-equipe.html', 'w', encoding='utf-8') as f:
    f.write(c)

print('Added arrow header to notre-equipe.html')
