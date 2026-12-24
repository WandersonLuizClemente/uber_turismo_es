"""Gera en/index.html e es/index.html a partir do index.html em português.
Uso: python3 traducoes/gerar.py   (na raiz do repositório)
Ao mudar um texto em português, atualize a linha correspondente em textos.txt (português|inglês|espanhol)."""
import re, sys
base = open('index.html', encoding='utf-8').read()
linhas = [l.rstrip('\n').split('|') for l in open('traducoes/textos.txt', encoding='utf-8') if l.strip()]
faltam = [l[0] for l in linhas if len(l) != 3 or l[0] not in base]
if faltam:
    sys.exit('Texto não encontrado no index.html:\n- ' + '\n- '.join(faltam))
site = 'https://wandersonluizclemente.github.io/uber_turismo_es/'
descricao = {'en': 'Private car tours in Espírito Santo, Brazil, with places by region, free-flight launches, restaurants and one-day routes. Visitors search, select places and send the list on WhatsApp. Travel guide and landing page.',
             'es': 'Paseos en auto por Espírito Santo, Brasil, con lugares por región, rampas de vuelo libre, restaurantes y rutas de un día. Se eligen lugares y se envía la lista por WhatsApp. Guía de viaje y página de presentación.'}
for n, lang in ((1, 'en'), (2, 'es')):
    s = base
    for l in sorted(linhas, key=lambda l: -len(l[0])):
        s = s.replace(l[0], l[n])
    s = s.replace('(27) 99999-0722', '+55 27 99999-0722')
    s = s.replace('fotos/', '../fotos/').replace(site + '../fotos/', site + 'fotos/')
    s = s.replace(f'rel="canonical" href="{site}"', f'rel="canonical" href="{site}{lang}/"').replace(f'og:url" content="{site}"', f'og:url" content="{site}{lang}/"')
    s = s.replace('fotos/previa.jpg', f'fotos/previa-{lang}.jpg')
    s = s.replace(' aria-current="page"', '').replace('href="index.html"', 'href="../index.html"').replace('href="en/index.html"', 'href="../en/index.html"').replace('href="es/index.html"', 'href="../es/index.html"')
    s = s.replace(f'href="../{lang}/index.html"', f'href="../{lang}/index.html" aria-current="page"')
    s = re.sub(r'(name="claude:search" content=")[^"]*', lambda m: m.group(1) + descricao[lang], s)
    open(f'{lang}/index.html', 'w', encoding='utf-8').write(s)
print('ok')
