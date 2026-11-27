# VinoFlow — Apresentação

Apresentação cinematográfica em 3D do **VinoFlow — Gestão inteligente para adegas**. Ao rolar a página, a câmera percorre uma adega à noite em 10 capítulos: garrafas, fardo de latas, cascos, nota fiscal, resultado do mês e as telas reais do protótipo, terminando nos planos.

Protótipo do sistema: https://vinoflow-nu.vercel.app

## Como abrir

O `index.html` é uma página única com tudo embutido (imagens em base64). Basta abrir no navegador ou publicar em qualquer hospedagem estática (Vercel, Netlify, GitHub Pages). A cena 3D usa [three.js](https://threejs.org) 0.149 carregado do jsDelivr.

## Como editar

1. Altere o texto ou a cena em `src/index.template.html`.
2. Troque imagens em `src/assets/` mantendo os nomes.
3. Gere a página final:

```bash
python3 src/build.py
```

## Estrutura

```text
index.html                  página final (gerada)
src/index.template.html     página com marcadores {{arquivo}} no lugar das imagens
src/assets/                 capturas do protótipo e logotipos
src/build.py                embute as imagens e gera o index.html
```

As telas mostram o protótipo com dados de uma adega de exemplo.
