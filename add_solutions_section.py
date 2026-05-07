import io
import re

with io.open('index.html', 'r', encoding='utf-8') as f:
    text = f.read()

# 1. Remove the blue background from the gallery texts
# Match background: rgba(0, 85, 255, 0.85); padding: 8px 16px; border-radius: 8px;
text = text.replace('background: rgba(0, 85, 255, 0.85); padding: 8px 16px; border-radius: 8px;', '')
# If padding is gone, the typography might need a tiny bit of space, but it's fine without it.
# Wait, let's keep it safe.

# 2. Inject the new "Nos Solutions Financières" block!
new_section = """
<!-- NOS SOLUTIONS FINANCIERES -->
<section style="background-color: #FFFFFF; padding: 100px 5vw; position: relative; z-index: 15;">
  <div style="max-width: 1200px; margin: 0 auto;">
    
    <div style="text-align: center; margin-bottom: 60px;">
      <h2 style="font-family: 'Plus Jakarta Sans', sans-serif; font-size: clamp(2rem, 4vw, 3rem); font-weight: 800; color: #0A1930;">
        Nos Solutions Financières
      </h2>
    </div>

    <div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(260px, 1fr)); gap: 20px;">
      
      <!-- Card 1 -->
      <div style="background: #FFFFFF; padding: 40px 30px; border: 1px solid #E2E8F0; border-bottom: 4px solid #0055FF; box-shadow: 0 4px 20px rgba(0,0,0,0.03); position: relative; overflow: hidden; display: flex; flex-direction: column;">
        
        <!-- Watermark -->
        <span style="position: absolute; top: 10px; right: 10px; font-size: 5rem; font-weight: 900; color: #F1F5F9; line-height: 1; user-select: none; z-index: 0;">01</span>
        
        <!-- Icon -->
        <div style="width: 40px; height: 40px; margin-bottom: 25px; position: relative; z-index: 1; color: #0055FF;">
          <svg fill="none" viewBox="0 0 24 24" stroke="currentColor" stroke-width="1.5">
            <path stroke-linecap="round" stroke-linejoin="round" d="M13.5 6H5.25A2.25 2.25 0 003 8.25v10.5A2.25 2.25 0 005.25 21h10.5A2.25 2.25 0 0018 18.75V10.5m-10.5 6L21 3m0 0h-5.25M21 3v5.25" />
          </svg>
        </div>
        
        <!-- Content -->
        <h4 style="font-size: 1.25rem; font-weight: 700; color: #0A1930; margin-bottom: 15px; position: relative; z-index: 1; line-height: 1.3;">Investissements privés &<br/> participations directes</h4>
        <p style="font-size: 0.85rem; color: #475569; line-height: 1.6; position: relative; z-index: 1;">Nous soutenons les entreprises à fort potentiel, à travers des investissements ciblés et des stratégies de croissance long terme.</p>
        
      </div>

      <!-- Card 2 -->
      <div style="background: #FFFFFF; padding: 40px 30px; border: 1px solid #E2E8F0; border-bottom: 4px solid #0055FF; box-shadow: 0 4px 20px rgba(0,0,0,0.03); position: relative; overflow: hidden; display: flex; flex-direction: column;">
        <span style="position: absolute; top: 10px; right: 10px; font-size: 5rem; font-weight: 900; color: #F1F5F9; line-height: 1; user-select: none; z-index: 0;">02</span>
        <div style="width: 40px; height: 40px; margin-bottom: 25px; position: relative; z-index: 1; color: #0055FF;">
          <svg fill="none" viewBox="0 0 24 24" stroke="currentColor" stroke-width="1.5">
            <path stroke-linecap="round" stroke-linejoin="round" d="M2.25 18.75a60.07 60.07 0 0115.797 2.101c.727.198 1.453-.342 1.453-1.096V18.75M3.75 4.5v.75A.75.75 0 013 6h-.75m0 0v-.375c0-.621.504-1.125 1.125-1.125H20.25M2.25 6v9m18-10.5v.75c0 .414.336.75.75.75h.75m-1.5-1.5h.375c.621 0 1.125.504 1.125 1.125v9.75c0 .621-.504 1.125-1.125 1.125h-.375m1.5-1.5H21a.75.75 0 00-.75.75v.75m0 0H3.75m0 0h-.375a1.125 1.125 0 01-1.125-1.125V15m1.5 1.5v-.75A.75.75 0 003 15h-.75M15 10.5a3 3 0 11-6 0 3 3 0 016 0zm3 0h.008v.008H18V10.5zm-12 0h.008v.008H6V10.5z" />
          </svg>
        </div>
        <h4 style="font-size: 1.25rem; font-weight: 700; color: #0A1930; margin-bottom: 15px; position: relative; z-index: 1; line-height: 1.3;">Financements sur<br/>mesure</h4>
        <p style="font-size: 0.85rem; color: #475569; line-height: 1.6; position: relative; z-index: 1;">Crédits, prêts ou refinancements : nous structurons des solutions adaptées à vos besoins, qu'il s'agisse d'expansion, d'acquisition ou de consolidation financière.</p>
      </div>

      <!-- Card 3 -->
      <div style="background: #FFFFFF; padding: 40px 30px; border: 1px solid #E2E8F0; border-bottom: 4px solid #0055FF; box-shadow: 0 4px 20px rgba(0,0,0,0.03); position: relative; overflow: hidden; display: flex; flex-direction: column;">
        <span style="position: absolute; top: 10px; right: 10px; font-size: 5rem; font-weight: 900; color: #F1F5F9; line-height: 1; user-select: none; z-index: 0;">03</span>
        <div style="width: 40px; height: 40px; margin-bottom: 25px; position: relative; z-index: 1; color: #0055FF;">
          <svg fill="none" viewBox="0 0 24 24" stroke="currentColor" stroke-width="1.5">
            <path stroke-linecap="round" stroke-linejoin="round" d="M15.042 21.672L13.684 16.6m0 0l-2.51 2.225.569-9.47 5.227 7.917-3.286-.672zM12 2.25V4.5m5.834.166l-1.591 1.591M20.25 10.5H18M7.757 14.743l-1.59 1.59M6 10.5H3.75m4.007-4.243l-1.59-1.59" />
          </svg>
        </div>
        <h4 style="font-size: 1.25rem; font-weight: 700; color: #0A1930; margin-bottom: 15px; position: relative; z-index: 1; line-height: 1.3;">Capital développement<br/>& mezzanine</h4>
        <p style="font-size: 0.85rem; color: #475569; line-height: 1.6; position: relative; z-index: 1;">Nous proposons des instruments hybrides, alliant flexibilité et sécurité, pour accompagner les projets de croissance à différents stades de maturité.</p>
      </div>

      <!-- Card 4 -->
      <div style="background: #FFFFFF; padding: 40px 30px; border: 1px solid #E2E8F0; border-bottom: 4px solid #0055FF; box-shadow: 0 4px 20px rgba(0,0,0,0.03); position: relative; overflow: hidden; display: flex; flex-direction: column;">
        <span style="position: absolute; top: 10px; right: 10px; font-size: 5rem; font-weight: 900; color: #F1F5F9; line-height: 1; user-select: none; z-index: 0;">04</span>
        <div style="width: 40px; height: 40px; margin-bottom: 25px; position: relative; z-index: 1; color: #0055FF;">
          <svg fill="none" viewBox="0 0 24 24" stroke="currentColor" stroke-width="1.5">
            <path stroke-linecap="round" stroke-linejoin="round" d="M2.25 21h19.5m-18-18v18m10.5-18v18m6-13.5V21M6.75 6.75h.75m-.75 3h.75m-.75 3h.75m3-6h.75m-.75 3h.75m-.75 3h.75M6.75 21v-3.375c0-.621.504-1.125 1.125-1.125h2.25c.621 0 1.125.504 1.125 1.125V21M3 3h12m-.75 4.5H21m-3.75 3.75h.008v.008h-.008v-.008zm0 3h.008v.008h-.008v-.008zm0 3h.008v.008h-.008v-.008z" />
          </svg>
        </div>
        <h4 style="font-size: 1.25rem; font-weight: 700; color: #0A1930; margin-bottom: 15px; position: relative; z-index: 1; line-height: 1.3;">Projets<br/>Immobiliers</h4>
        <p style="font-size: 0.85rem; color: #475569; line-height: 1.6; position: relative; z-index: 1;">De la conception à la réalisation, AMC Investment investit dans des projets immobiliers innovants et durables, générant une valeur pérenne pour nos investisseurs.</p>
      </div>

    </div>
  </div>
</section>
"""

# Insert the new section right before `<section 20;"="" id="services-grid-section"`
target_tag = '<section 20;"="" id="services-grid-section"'
if target_tag in text:
    text = text.replace(target_tag, new_section + '\n' + target_tag)
else:
    # If the malformed tag was fixed in a previous rewrite, look for standard id
    fallback_tag = 'id="services-grid-section"'
    idx = text.find(fallback_tag)
    if idx != -1:
        # Find start of section
        section_start = text.rfind('<section', 0, idx)
        text = text[:section_start] + new_section + '\n' + text[section_start:]

with io.open('index.html', 'w', encoding='utf-8') as f:
    f.write(text)

print('Success.')
