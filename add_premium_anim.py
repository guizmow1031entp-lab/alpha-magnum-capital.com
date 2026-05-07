with open('index.html', 'r', encoding='utf-8') as f:
    c = f.read()

# Add CSS for reveal
reveal_css = '''<style id="premium-animations">
.reveal-up {
  opacity: 0;
  transform: translateY(40px);
  transition: all 1s cubic-bezier(0.16, 1, 0.3, 1);
}
.reveal-up.revealed {
  opacity: 1;
  transform: translateY(0);
}
.reveal-fade {
  opacity: 0;
  transition: opacity 1.2s ease-in-out;
}
.reveal-fade.revealed {
  opacity: 1;
}
</style>
</head>'''

if 'premium-animations' not in c:
    c = c.replace('</head>', reveal_css)

# Add JS for reveal
reveal_js = '''<!-- PREMIUM SCROLL ANIMATIONS -->
<script>
document.addEventListener("DOMContentLoaded", () => {
  const observer = new IntersectionObserver((entries) => {
    entries.forEach(entry => {
      if (entry.isIntersecting) {
        entry.target.classList.add('revealed');
      }
    });
  }, { threshold: 0.1 });
  
  document.querySelectorAll('.reveal-up, .reveal-fade').forEach(el => observer.observe(el));
});
</script>
</body>'''

if 'PREMIUM SCROLL ANIMATIONS' not in c:
    c = c.replace('</body>', reveal_js)

# Add reveal-up to some common elements globally via Regex!

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(c)

print('Added premium animations engine to index.html')
