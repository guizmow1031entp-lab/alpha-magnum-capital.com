import re

with open('index.html', 'r', encoding='utf-8') as f:
    text = f.read()

# 1. Modify Logo color using CSS filter to match the Gold (#FFD700)
logo_css = """
  /* Filtre dynamique pour donner au logo une teinte Or correspondant au site */
  img[alt="Alpha Magnum Logo"] {
    filter: brightness(0) invert(83%) sepia(38%) saturate(545%) hue-rotate(3deg) brightness(104%) contrast(103%);
  }
  img[alt="Alpha Magnum Logo"]:hover {
    filter: brightness(0) invert(83%) sepia(38%) saturate(1045%) hue-rotate(3deg) brightness(115%) contrast(103%) drop-shadow(0 0 10px rgba(255, 215, 0, 0.5));
  }
</style>
"""
text = text.replace('</style>', logo_css, 1)

# 2. Insert Ultra-Premium Preloader
preloader_html = """
  <!-- ══════════════ PRE-LOADER ALPHA ══════════════ -->
  <div id="alpha-preloader" style="position: fixed; top: 0; left: 0; width: 100vw; height: 100vh; background: #030305; z-index: 9999999; display: flex; flex-direction: column; justify-content: center; align-items: center; overflow: hidden;">
    <div style="font-family: 'Playfair Display', serif; font-size: 2.2rem; color: #FFD700; letter-spacing: 6px; text-transform: uppercase; font-weight: 500; animation: preloaderFadeText 1.8s ease-out forwards;">
      Alpha Magnum Capital
    </div>
    <div style="margin-top: 25px; width: 0; height: 1px; background: linear-gradient(90deg, transparent, #FFD700, transparent); animation: preloaderLine 1.8s cubic-bezier(0.8, 0, 0.2, 1) forwards;"></div>
  </div>
  <style>
    @keyframes preloaderFadeText {
      0% { opacity: 0; transform: translateY(15px); filter: blur(8px); }
      40% { opacity: 1; transform: translateY(0); filter: blur(0px); text-shadow: 0 0 20px rgba(255, 215, 0, 0.4); }
      80% { opacity: 1; transform: translateY(0); filter: blur(0px); text-shadow: 0 0 40px rgba(255, 215, 0, 0.6); }
      100% { opacity: 0; transform: translateY(-10px); filter: blur(10px); }
    }
    @keyframes preloaderLine {
      0% { width: 0; opacity: 0; }
      40% { width: 250px; opacity: 1; }
      80% { width: 300px; opacity: 1; }
      100% { width: 0; opacity: 0; }
    }
  </style>
  <script>
    document.addEventListener("DOMContentLoaded", () => {
      // Dure exactement 2 secondes, puis se retire
      setTimeout(() => {
        const pl = document.getElementById("alpha-preloader");
        if(pl) {
           pl.style.transition = "opacity 0.6s ease-in-out";
           pl.style.opacity = "0";
           setTimeout(() => pl.remove(), 600);
        }
      }, 1900);
    });
  </script>
"""
text = text.replace('<!-- ══════════════ PRE-LOADER ALPHA ══════════════ -->', preloader_html)

# 3. Replace ALPHA ACTIVE with ALPHA MAGNUM ACTIVE
text = text.replace('content: "ALPHA ACTIVE";', 'content: "ALPHA MAGNUM ACTIVE";')

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(text)

print("Preloader added, logo colored, and text updated!")
