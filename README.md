# Roteiro turístico capixaba

Página com 36 lugares do Espírito Santo, busca, filtro por região, quatro roteiros de um dia e envio da lista pelo WhatsApp.

- `index.html`: a página completa, sem etapa de build. Abra no navegador.
- `fotos/`: fotos dos lugares. Autores e licenças em `CREDITOS.md`; mantenha os créditos ao reutilizar.
- `qrcode-whatsapp.png`: QR Code para impressão, que abre o WhatsApp (27) 99999-0722.

## Editar

Os lugares ficam na lista `L` e os roteiros na lista `R`, no fim do `index.html`. Os roteiros usam a posição do lugar em `L`, contando a partir de 0. A lista `F` liga cada foto ao lugar pela mesma posição. Para trocar o número, altere `FONE`, os links e textos visíveis e gere um novo QR Code.

## Publicar no GitHub Pages

Em Settings > Pages, escolha Deploy from a branch, a branch `main` e a pasta `/ (root)`.
