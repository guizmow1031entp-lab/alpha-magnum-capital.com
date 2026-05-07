import io
from bs4 import BeautifulSoup

with io.open('index.html', 'r', encoding='utf-8') as f:
    text = f.read()

soup = BeautifulSoup(text, 'html.parser')

wrapper = soup.find('div', class_='hero-logo-wrapper')
if wrapper:
    style = wrapper.get('style', '')
    
    # We will build a totally fresh inline style combining the old position block and the new elegant soft circle
    new_style = "position: relative; left: -40px; margin: 0 auto 35px -40px; width: 330px; height: 330px; background: radial-gradient(circle at center, rgba(30, 30, 36, 0.5), rgba(5, 5, 10, 0.7)); backdrop-filter: blur(10px); -webkit-backdrop-filter: blur(10px); border-radius: 50%; display: flex; align-items: center; justify-content: center; box-shadow: 0 15px 35px rgba(0,0,0,0.2), inset 0 0 0 1px rgba(255,255,255,0.08); animation: fadeInReveal 1s ease-out forwards; transition: transform 0.5s ease;"
    
    # The previous style string might have had `margin: 0 auto 35px -40px;`, I had placed `-40px` instead of `auto` in the previous fix script to align it correctly, I'll preserve it cleanly.
    # Actually wait! In previous scripts I made `margin: 0 auto 35px -40px` with `left:-40px` inside it, or just `margin: 0 auto 35px -40px;`. I will retain position relative.
    
    # Let's extract the exact positional part just in case I am erasing margin:
    # Actually the safest is just replacing the raw style.
    
    wrapper['style'] = "position: relative; left: -40px; margin: 0 auto 35px -40px; width: 340px; height: 340px; background: rgba(0, 0, 0, 0.4); backdrop-filter: blur(12px); -webkit-backdrop-filter: blur(12px); border-radius: 50%; display: flex; align-items: center; justify-content: center; box-shadow: 0 15px 40px rgba(0, 0, 0, 0.3), inset 0 0 0 1px rgba(255, 255, 255, 0.05); animation: fadeInReveal 1s ease-out forwards; transition: transform 0.5s ease;"
    
    img = wrapper.find('img')
    if img:
        img['height'] = '310' # Enlarge slightly more
        img['style'] = 'filter: drop-shadow(0 10px 20px rgba(0, 85, 255, 0.4)); transform: scale(1.05);'

with io.open('index.html', 'w', encoding='utf-8') as f:
    f.write(str(soup))

print("Soft black circle added, logo enlarged.")
