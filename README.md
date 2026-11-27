# 📸 Kit de Prompts: suas fotos com IA

**E-book gratuito com 12 prompts para transformar uma selfie comum em fotos profissionais, lifestyle e criativas, usando o ChatGPT.**

por **Tatá** · [@tataaiworld](https://www.instagram.com/tataaiworld/)

<p align="center">
  <img src="assets/capa.png" alt="Capa do e-book Kit de Prompts: suas fotos com IA" width="360">
</p>

<p align="center">
  <a href="https://github.com/tsichero/kit-prompts-fotos-ia/raw/main/Kit-de-Prompts-Fotos-com-IA.pdf"><strong>⬇️ Baixar o e-book (PDF, grátis)</strong></a>
</p>

---

## O que tem dentro

- **O método em 2 blocos:** um *bloco base*, que protege o seu rosto, e um *bloco de pose*, que define a cena.
- **12 poses prontas para copiar e colar**, em 3 categorias:

| Profissionais | Lifestyle | Criativas |
|---|---|---|
| 01 · Foto de perfil clássica | 05 · Andando na cidade | 09 · Editorial de moda |
| 02 · Braços cruzados | 06 · Rindo no café | 10 · Golden hour ao ar livre |
| 03 · Trabalhando no notebook | 07 · Encostada na parede | 11 · Pôr do sol na praia |
| 04 · Palestrante no palco | 08 · Olhando por cima do ombro | 12 · Com o seu pet |

- **Como personalizar** roupa, fundo e formato (feed, stories, foto de perfil).
- **O que fazer quando a IA muda o seu rosto.**

<p align="center">
  <img src="assets/galeria.png" alt="Página de exemplos do e-book" width="300">
  &nbsp;&nbsp;
  <img src="assets/pose-exemplo.png" alt="Página de uma pose com o prompt completo" width="300">
</p>

## Como usar

1. Abra o ChatGPT e **anexe uma selfie sua**, de preferência de frente e com boa luz.
2. Escolha uma pose no e-book e **copie o prompt completo** da página dela.
3. Envie. Se o rosto vier diferente, responda na mesma conversa:
   *"mantenha o rosto idêntico ao da foto original, só ajuste o cenário e a pose"*.

## Por que funciona

O erro mais comum é pedir à IA "deixa a foto bonita". Sem limites, ela "melhora" o rosto até virar outra pessoa. O bloco base diz explicitamente **o que não pode mudar** (traços, pele, sardas, cabelo, proporções e idade), e o bloco de pose descreve **só a cena**: enquadramento, roupa, fundo, luz e lente.

## Como o e-book foi feito

O PDF é gerado por código a partir de um único arquivo de conteúdo:

- [`src/build.py`](src/build.py): define as poses e monta o HTML de todas as páginas.
- [`src/style.css`](src/style.css): o layout em A5 (cores, tipografia, páginas).
- [`src/render_pdf.js`](src/render_pdf.js): converte o HTML em PDF com Playwright (Chromium).

```bash
python3 src/build.py
node src/render_pdf.js "$PWD/src"
```

> As fotos usadas nas páginas não estão incluídas na pasta `src/`. Para gerar o PDF de novo, coloque as imagens com os mesmos nomes de arquivo ao lado do `build.py`.

---

Gostou? Me marca em [@tataaiworld](https://www.instagram.com/tataaiworld/) com a sua foto. 💜

*Uso pessoal livre. Os prompts podem ser usados à vontade; a redistribuição do PDF deve manter os créditos.*
