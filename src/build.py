"""Gera ebook.html (A5) com o kit de prompts. Renderizar com render_pdf.js."""
import html

BASE = """Use a foto anexada como única referência de identidade. Mantenha exatamente meu rosto, traços, textura da pele, sardas e marcas, cor dos olhos, formato do nariz, cor e textura do cabelo e as proporções do meu rosto e do corpo. Não afine o rosto, não suavize a pele e não mude minha idade.
Fotografia realista, pele com textura natural, cores naturais.
Não adicione texto, logotipos nem marcas d'água."""

SECOES = [
  ("Poses profissionais", "Para foto de perfil, LinkedIn, site e apresentações.", [
    ("Foto de perfil clássica", "Instagram, LinkedIn, WhatsApp",
     "Retrato de cabeça e ombros, de frente, olhando para a câmera com sorriso leve. Rosto ocupando cerca de 60% da imagem, com espaço acima da cabeça para corte circular. Blazer preto liso. Fundo degradê liso em lilás claro e bege. Luz suave de estúdio. Lente 85 mm. Formato quadrado."),
    ("Braços cruzados, confiante", "Site, apresentação, \"sobre mim\"",
     "Meio corpo, braços cruzados de forma relaxada, leve sorriso confiante, olhando para a câmera. Camisa social clara. Fundo: escritório moderno desfocado, com plantas e luz natural de janela. Lente 50 mm, f/2.8. Formato vertical 4:5."),
    ("Trabalhando no notebook", "Posts sobre rotina e trabalho",
     "Sentada a uma mesa de madeira clara com notebook aberto, mãos sobre o teclado, olhando para a câmera com sorriso natural, como se tivesse sido interrompida no meio do trabalho. Roupa casual elegante. Ambiente de coworking iluminado e desfocado ao fundo. Formato vertical 4:5."),
    ("Palestrante no palco", "Divulgar aulas, eventos e autoridade",
     "Em pé num palco, segurando um microfone, falando com expressão animada e gesticulando com a outra mão. Roupa social moderna. Luz de palco quente vinda de cima, plateia desfocada e escura em primeiro plano. Lente 70-200 mm. Formato vertical 4:5."),
  ]),
  ("Poses lifestyle", "Para o feed parecer vivo, real e próximo.", [
    ("Andando na cidade", "Feed e reels com movimento",
     "Corpo inteiro, caminhando numa calçada urbana, passo natural em movimento, olhando levemente para o lado com sorriso espontâneo. Roupa casual estilosa. Rua com prédios e árvores, desfocada. Luz de fim de tarde. Estilo fotografia de rua editorial. Formato vertical 4:5."),
    ("Rindo no café", "Posts leves e de bastidores",
     "Sentada à mesa de um café aconchegante, segurando uma xícara com as duas mãos, rindo de forma espontânea, olhando para fora do enquadramento. Luz natural de janela lateral. Fundo com balcão e plantas desfocados. Estilo foto espontânea, não posada. Formato vertical 4:5."),
    ("Encostada na parede, luz de janela", "Posts reflexivos e frases",
     "Meio corpo, encostada numa parede clara, rosto virado levemente para a janela, olhar sereno. Luz natural lateral criando sombras suaves. Roupa em tons neutros. Estilo retrato editorial minimalista. Formato vertical 4:5."),
    ("Olhando por cima do ombro", "Capa de reels e destaque",
     "De costas para a câmera, virando o rosto por cima do ombro, olhando para a câmera com um meio sorriso. Cabelo solto em movimento. Fundo ao ar livre desfocado, com luz dourada de pôr do sol vinda de trás (contraluz). Formato vertical 4:5."),
  ]),
  ("Poses criativas", "Para chamar atenção e sair do comum.", [
    ("Editorial de moda, fundo colorido", "Posts de impacto e capas",
     "Corpo inteiro, pose de editorial de moda, uma mão no bolso, peso do corpo numa perna só, olhando para a câmera com expressão confiante. Look monocromático elegante. Fundo de estúdio liso em cor vibrante (terracota). Luz de estúdio forte e limpa. Formato vertical 4:5."),
    ("Golden hour ao ar livre", "Foto de perfil mais calorosa",
     "Close do rosto e ombros, sorrindo de verdade, olhando para a câmera. Ao ar livre num campo aberto, sol baixo de fim de tarde iluminando o cabelo por trás. Tons dourados e quentes. Lente 85 mm, fundo bem desfocado. Formato vertical 4:5."),
    ("Pôr do sol na praia", "Stories e datas especiais",
     "Corpo inteiro, em pé na areia perto do mar, vestido leve esvoaçando com o vento, olhando para o horizonte de perfil. Pôr do sol alaranjado e reflexo na água. Estilo fotografia de viagem. Formato vertical 9:16 (stories)."),
    ("Com o seu pet", "Posts afetivos (e muito compartilháveis)",
     "Sentada no chão de uma sala aconchegante, abraçando um cachorro de pelagem caramelo que olha para a câmera, eu rindo e olhando para ele. Luz natural suave. Estilo foto de família espontânea. Formato vertical 4:5. Se eu anexar uma foto do meu pet, mantenha exatamente a aparência dele."),
  ]),
]

EXEMPLOS = {1: "depois.jpg", 3: "p-notebook.jpg", 4: "p-palco.jpg", 5: "p-cidade.jpg", 6: "p-cafe.jpg"}
e = html.escape
pages = []

# Capa
pages.append("""
<section class="page cover">
  <div class="cover-photo"><img src="capa-escritorio.jpg"></div>
  <div class="cover-text">
    <div class="kicker">E-book gratuito</div>
    <h1>Kit de Prompts:<br><em>suas fotos com IA</em></h1>
    <p class="sub">12 poses testadas para transformar uma selfie comum em fotos profissionais, lifestyle e criativas.</p>
    <div class="by">por Tatá · @tataaiworld</div>
  </div>
</section>""")

# Como funciona
pages.append("""
<section class="page">
  <div class="kicker">Antes de começar</div>
  <h2>Uma selfie. <em>Um prompt.</em></h2>
  <div class="ba">
    <figure><img src="selfie-original.jpg" style="object-position:50% 30%"><figcaption>ANTES</figcaption></figure>
    <div class="arrow">→</div>
    <figure><img src="depois.jpg"><figcaption class="v">DEPOIS</figcaption></figure>
  </div>
  <p class="body">Essa foto profissional saiu de uma selfie tirada no carro. O segredo não é pedir "deixa bonita": é dizer à IA <b>o que ela não pode mudar</b> e <b>exatamente a cena que você quer</b>.</p>
  <p class="body">Este kit funciona em duas peças: um <b>bloco base</b>, que protege o seu rosto, e um <b>bloco de pose</b>, que define a cena.</p>
  <div class="foot"><span>@tataaiworld</span><span class="pn"></span></div>
</section>""")

# Galeria
pages.append("""
<section class="page">
  <div class="kicker">O que você vai criar</div>
  <h2>A mesma pessoa. <em>Várias fotos.</em></h2>
  <p class="body" style="margin-top:3mm">Todas estas fotos partiram de selfies comuns, usando o método deste kit.</p>
  <div class="grid">
    <img src="p-mao-queixo.jpg"><img src="p-mao-cabelo.jpg"><img src="p-notebook.jpg">
    <img src="p-palco.jpg"><img src="p-cidade.jpg"><img src="p-cafe.jpg">
  </div>
  <div class="foot"><span>@tataaiworld</span><span class="pn"></span></div>
</section>""")

# Como usar + base
pages.append(f"""
<section class="page">
  <div class="kicker">Como usar</div>
  <h2>3 passos</h2>
  <ol class="steps">
    <li><b>Abra o ChatGPT e anexe uma selfie sua</b>, de preferência de frente e com boa luz.</li>
    <li><b>Escolha uma pose</b> e copie o prompt completo da página dela. O bloco base já vem junto.</li>
    <li><b>Envie.</b> Se o rosto vier diferente, responda na mesma conversa: <i>"mantenha o rosto idêntico ao da foto original, só ajuste o cenário e a pose"</i>.</li>
  </ol>
  <div class="label">🔒 Bloco base · vem no começo de todos os prompts</div>
  <div class="code">{e(BASE).replace(chr(10), '<br>')}</div>
  <div class="foot"><span>@tataaiworld</span><span class="pn"></span></div>
</section>""")

n = 0
for titulo, desc, poses in SECOES:
    pages.append(f"""
<section class="page divider">
  <div class="kicker">Seção</div>
  <h2 class="big">{e(titulo)}</h2>
  <p class="sub">{e(desc)}</p>
  <ul class="toc">{''.join(f'<li><span>{n+i+1:02d}</span>{e(p[0])}</li>' for i, p in enumerate(poses))}</ul>
  <div class="foot"><span>@tataaiworld</span><span class="pn"></span></div>
</section>""")
    for nome, uso, prompt in poses:
        n += 1
        ex = EXEMPLOS.get(n)
        ex_html = f'<figure class="ex"><img src="{ex}"><figcaption>Exemplo real · @tataaiworld</figcaption></figure>' if ex else ''
        pages.append(f"""
<section class="page">
  <div class="pose-head"><div class="num">{n:02d}</div><div><div class="kicker">{e(titulo)}</div><h3>{e(nome)}</h3></div></div>
  <div class="uso"><b>Ideal para:</b> {e(uso)}</div>
  <div class="label">Prompt completo · copie tudo e cole no ChatGPT com a sua selfie</div>
  <div class="code"><span class="lock">{e(BASE).replace(chr(10), '<br>')}</span><br><br>{e(prompt)}</div>
  <div class="tip">🔒 A parte em lilás é o bloco base: protege o seu rosto. A parte em branco é a pose.</div>
  {ex_html}
  <div class="foot"><span>@tataaiworld</span><span class="pn"></span></div>
</section>""")

# Personalize + problemas
pages.append("""
<section class="page">
  <div class="kicker">Personalize</div>
  <h2>Troque <em>só uma linha.</em></h2>
  <div class="card"><b>Roupa</b><p>"Roupa: [descreva a peça e a cor]"</p></div>
  <div class="card"><b>Fundo</b><p>"Fundo: [cor ou lugar]". Dica: o fundo deve contrastar com o seu cabelo.</p></div>
  <div class="card"><b>Formato</b><p><b>4:5</b> para o feed · <b>9:16</b> para stories e reels · <b>quadrado</b> para foto de perfil</p></div>
  <div class="foot"><span>@tataaiworld</span><span class="pn"></span></div>
</section>""")
pages.append("""
<section class="page">
  <div class="kicker">Quando der errado</div>
  <h2>O rosto <em>mudou?</em></h2>
  <div class="card"><b>1. Gere de novo</b><p>A IA erra mais do que parece. Às vezes a segunda tentativa já sai fiel.</p></div>
  <div class="card"><b>2. Corrija na mesma conversa</b><p>"Mantenha o rosto idêntico ao da foto original, só ajuste o cenário e a pose."</p></div>
  <div class="card"><b>3. Use duas fotos</b><p>Anexe duas selfies de ângulos diferentes e escreva: "use as duas fotos como referência do meu rosto".</p></div>
  <p class="body small">Poses de corpo inteiro e de costas (05, 08, 09 e 11) mudam mais o rosto. Para elas, use fotos de referência bem nítidas.</p>
  <div class="foot"><span>@tataaiworld</span><span class="pn"></span></div>
</section>""")

# Fechamento
pages.append("""
<section class="page closing">
  <div class="avatar"><img src="depois.jpg"></div>
  <h2>Gostou?<br><em>Me mostra!</em></h2>
  <p class="body">Testou alguma pose? Me marca em <b>@tataaiworld</b> com a sua foto. Eu adoro ver os resultados.</p>
  <p class="body">Lá no perfil tem prompt novo, ferramentas testadas e IA explicada sem enrolação.</p>
  <div class="cta">Siga @tataaiworld</div>
  <p class="who">Tatá · Médica Veterinária e Especialista em IA</p>
</section>""")

CSS = open(__file__.replace("build.py", "style.css")).read()
doc = f"""<!doctype html><html lang="pt-BR"><head><meta charset="utf-8">
<title>Kit de Prompts: suas fotos com IA</title>
<link href="https://fonts.googleapis.com/css2?family=Fraunces:ital,opsz,wght@0,9..144,600;0,9..144,800;1,9..144,500&display=swap" rel="stylesheet">
<style>{CSS}</style></head><body>{''.join(pages)}</body></html>"""
open(__file__.replace("build.py", "ebook.html"), "w").write(doc)
print("páginas:", len(pages))
