# Roteiro turístico capixaba

Página com 44 lugares do Espírito Santo, busca, filtro por região, 14 indicações de onde comer, onze roteiros de um dia e envio da lista pelo WhatsApp.

- `index.html`: a página completa, sem etapa de build. Abra no navegador.
- `fotos/`: fotos dos lugares. Autores e licenças em `CREDITOS.md`; mantenha os créditos ao reutilizar.
- `qrcode-whatsapp.png`: QR Code para impressão, que abre o WhatsApp (27) 99999-0722.

- `en/` e `es/`: versões em inglês e espanhol, geradas a partir do português.
- `fotos/previa*.jpg`: imagem que aparece ao compartilhar o link.

## Editar

Os lugares ficam na lista `L` e os roteiros na lista `R`, no fim do `index.html`. Os roteiros usam o nome do lugar exatamente como está em `L`. Para reabrir um lugar fechado, como o Morro do Moreno, apague o aviso e o `1` no fim da linha dele. Os restaurantes ficam na lista `C`. A lista `F` liga cada foto ao lugar pela mesma posição. Para trocar o número, altere `FONE`, os links e textos visíveis e gere um novo QR Code.

Depois de editar o `index.html`, rode `python3 traducoes/gerar.py` para atualizar as versões em inglês e espanhol. Se mudou algum texto, atualize antes a linha dele em `traducoes/textos.txt`.

## Publicar no GitHub Pages

Em Settings > Pages, escolha Deploy from a branch, a branch `main` e a pasta `/ (root)`.
