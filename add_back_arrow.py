import re

with open('c:\\Users\\caucheteux\\Documents\\Antigravity\\SITE WEB\\alpha magnum capital\\mentions-legales.html', 'r', encoding='utf-8') as f:
    content = f.read()

back_arrow = '<a href="index.html" style="display: inline-flex; align-items: center; gap: 8px; color: #3B82F6; text-decoration: none; font-weight: 600; margin-bottom: 30px; transition: color 0.3s;" onmouseover="this.style.color=\'#60A5FA\'" onmouseout="this.style.color=\'#3B82F6\'"><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><line x1="19" y1="12" x2="5" y2="12"></line><polyline points="12 19 5 12 12 5"></polyline></svg> Retour à l\'accueil</a>'

content = re.sub(r'(<h1[^>]*>Mentions Légales</h1>)', back_arrow + r'\n      \1', content)

with open('c:\\Users\\caucheteux\\Documents\\Antigravity\\SITE WEB\\alpha magnum capital\\mentions-legales.html', 'w', encoding='utf-8') as f:
    f.write(content)

print("Added back arrow to mentions-legales.html")
