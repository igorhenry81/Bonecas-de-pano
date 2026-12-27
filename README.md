# bonecasdepano.com.br — Next.js

Página de vendas do Curso Bonecas de Pano, migrada de HTML estático para Next.js (App Router).

## Onde alterar cada coisa

| O quê | Arquivo |
|---|---|
| Links de checkout (Cakto) | `lib/checkout.ts` |
| Título, descrição, scripts (Sentinel, painel.cyou) | `app/layout.tsx` |
| Estilos (cores, tamanhos, espaçamentos) | `app/globals.css` |
| Ordem das seções | `app/page.tsx` |
| Cada seção | `components/*.tsx` |
| Popup do Básico + temporizador | `components/PopupBasico.tsx` (único componente com JS no navegador) |
| Imagens | `public/img/` (o Next gera AVIF/WebP no tamanho certo) |
| Fontes | `public/fonts/` |

Outras páginas antigas continuam em `public/v2/` (/v2) e `public/antiga/` (/antiga).
A página HTML original está guardada em `legacy/index-original.html`.

## Comandos

```bash
npm install
npm run dev     # http://localhost:3000
npm run build   # build de produção
```
