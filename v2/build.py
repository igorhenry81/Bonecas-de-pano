# Gera v2/index.html (página BR no modelo da v2 LATAM). Rode: python3 v2/build.py
import os

I = {
 'check': '<path d="M20 6 9 17l-5-5"></path>',
 'box': '<path d="M11 21.73a2 2 0 0 0 2 0l7-4A2 2 0 0 0 21 16V8a2 2 0 0 0-1-1.73l-7-4a2 2 0 0 0-2 0l-7 4A2 2 0 0 0 3 8v8a2 2 0 0 0 1 1.73z"></path><path d="M12 22V12"></path><path d="m3.3 7 7.703 4.734a2 2 0 0 0 1.994 0L20.7 7"></path><path d="m7.5 4.27 9 5.15"></path>',
 'help': '<circle cx="12" cy="12" r="10"></circle><path d="M9.09 9a3 3 0 0 1 5.83 1c0 2-3 3-3 3"></path><path d="M12 17h.01"></path>',
 'ruler': '<path d="M21.3 15.3a2.4 2.4 0 0 1 0 3.4l-2.6 2.6a2.4 2.4 0 0 1-3.4 0L2.7 8.7a2.41 2.41 0 0 1 0-3.4l2.6-2.6a2.41 2.41 0 0 1 3.4 0Z"></path><path d="m14.5 12.5 2-2"></path><path d="m11.5 9.5 2-2"></path><path d="m8.5 6.5 2-2"></path><path d="m17.5 15.5 2-2"></path>',
 'list': '<path d="M10 12h11"></path><path d="M10 18h11"></path><path d="M10 6h11"></path><path d="M4 10h2"></path><path d="M4 6h1v4"></path><path d="M6 18H4c0-1 2-2 2-3s-1-1.5-2-1"></path>',
 'spark': '<path d="M9.937 15.5A2 2 0 0 0 8.5 14.063l-6.135-1.582a.5.5 0 0 1 0-.962L8.5 9.936A2 2 0 0 0 9.937 8.5l1.582-6.135a.5.5 0 0 1 .963 0L14.063 8.5A2 2 0 0 0 15.5 9.937l6.135 1.581a.5.5 0 0 1 0 .964L15.5 14.063a2 2 0 0 0-1.437 1.437l-1.582 6.135a.5.5 0 0 1-.963 0z"></path><path d="M20 3v4"></path><path d="M22 5h-4"></path><path d="M4 17v2"></path><path d="M5 18H3"></path>',
 'clock': '<circle cx="12" cy="12" r="10"></circle><polyline points="12 6 12 12 16 14"></polyline>',
 'file': '<path d="M15 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V7Z"></path><path d="M14 2v4a2 2 0 0 0 2 2h4"></path><path d="M12 18v-6"></path><path d="m9 15 3 3 3-3"></path>',
 'scissors': '<circle cx="6" cy="6" r="3"></circle><path d="M8.12 8.12 12 12"></path><path d="M20 4 8.12 15.88"></path><circle cx="6" cy="18" r="3"></circle><path d="M14.8 14.8 20 20"></path>',
 'smile': '<circle cx="12" cy="12" r="10"></circle><path d="M8 14s1.5 2 4 2 4-2 4-2"></path><line x1="9" x2="9.01" y1="9" y2="9"></line><line x1="15" x2="15.01" y1="9" y2="9"></line>',
 'gift': '<rect x="3" y="8" width="18" height="4" rx="1"></rect><path d="M12 8v13"></path><path d="M19 12v7a2 2 0 0 1-2 2H7a2 2 0 0 1-2-2v-7"></path><path d="M7.5 8a2.5 2.5 0 0 1 0-5A4.8 8 0 0 1 12 8a4.8 8 0 0 1 4.5-5 2.5 2.5 0 0 1 0 5"></path>',
 'shield': '<path d="M20 13c0 5-3.5 7.5-7.66 8.95a1 1 0 0 1-.67-.01C7.5 20.5 4 18 4 13V6a1 1 0 0 1 1-1c2 0 4.5-1.2 6.24-2.72a1.17 1.17 0 0 1 1.52 0C14.51 3.81 17 5 19 5a1 1 0 0 1 1 1z"></path><path d="m9 12 2 2 4-4"></path>',
 'zap': '<path d="M4 14a1 1 0 0 1-.78-1.63l9.9-10.2a.5.5 0 0 1 .86.46l-1.92 6.02A1 1 0 0 0 13 10h7a1 1 0 0 1 .78 1.63l-9.9 10.2a.5.5 0 0 1-.86-.46l1.92-6.02A1 1 0 0 0 11 14z"></path>',
 'card': '<rect width="20" height="14" x="2" y="5" rx="2"></rect><line x1="2" x2="22" y1="10" y2="10"></line>',
 'left': '<path d="m15 18-6-6 6-6"></path>',
 'right': '<path d="m9 18 6-6-6-6"></path>',
 'mail': '<rect width="20" height="16" x="2" y="4" rx="2"></rect><path d="m22 7-8.97 5.7a1.94 1.94 0 0 1-2.06 0L2 7"></path>',
 'devices': '<path d="M18 8V6a2 2 0 0 0-2-2H4a2 2 0 0 0-2 2v7a2 2 0 0 0 2 2h8"></path><path d="M10 19v-3.96 3.15"></path><path d="M7 19h5"></path><rect width="6" height="10" x="16" y="12" rx="2"></rect>',
 'x': '<path d="M18 6 6 18"></path><path d="m6 6 12 12"></path>',
}

def ic(name, size=20, extra=''):
    return (f'<svg stroke="currentColor" fill="none" stroke-width="2" viewBox="0 0 24 24" stroke-linecap="round" '
            f'stroke-linejoin="round" aria-hidden="true" height="{size}" width="{size}" xmlns="http://www.w3.org/2000/svg"{extra}>{I[name]}</svg>')

ARROW = '<span aria-hidden="true">→</span>'
CK_COMPLETO = 'https://pay.kirvano.com/dad8aac4-d567-4c05-9198-59341f856875'
CK_DOWNSELL = 'https://pay.kirvano.com/8319d1a3-9c57-474d-9250-d591d93b34b5'
CK_BASICO = 'https://pay.kirvano.com/a374ddce-db29-4779-b961-b2ea7ff1499c'

def composition(compact=False, eager=False):
    lazy = '' if eager else ' loading="lazy"'
    cls = 'product-composition product-composition--compact' if compact else 'product-composition'
    prio = ' fetchpriority="high"' if eager else ''
    return f'''<div class="{cls}" aria-label="Fotos reais do Curso Bonecas de Pano"><img class="product-sheet product-sheet--left" alt="Boneca Eva do curso"{lazy} width="300" height="400" src="/v2/assets/hero-muneca-eva.webp"><img class="product-sheet product-sheet--right" alt="Boneca Charlotte do curso"{lazy} width="300" height="400" src="/v2/assets/hero-muneca-charlotte.webp"><img class="product-cover" alt="Mariana com as bonecas do curso"{lazy}{prio} width="1024" height="827" src="/img/hero.webp"><img class="phone-landscape" alt="Aula real do curso passando no celular"{lazy} width="754" height="474" src="/v2/assets/phone-clase.webp"><div class="quantity-seal"><strong>+70</strong><span>VIDEO<br>AULAS</span></div></div>'''

hero_bullets = ['Comece do zero com um passo a passo visual para cada etapa do processo.',
                'Tudo costurado à mão: você não precisa de máquina de costura.',
                'Saiba sempre qual material usar e qual é o próximo passo.']
pains = [('box','Não sabe quais materiais usar'),('help','Nunca costurou'),('ruler','Os moldes confundem'),
         ('list','Não sabe por onde começar'),('spark','Falta um acabamento caprichado'),('clock','Quer aprender no seu ritmo')]
dolls = [('boneca-1.webp','Boneca de pano'),('boneca-2.webp','Boneca de pano'),('boneca-3.webp','Boneca de pano'),('boneca-4.webp','Boneca de pano'),
         ('roupa-1.png','Roupinha de boneca'),('roupa-2.png','Roupinha de boneca'),('roupa-3.png','Sapatinho de boneca'),('roupa-4.png','Sapatinho de boneca')]
mech = [('box','Separe os materiais','Conheça os tecidos e materiais que você vai usar antes de começar.'),
        ('file','Use o molde','Imprima o molde e prepare cada parte da boneca.'),
        ('scissors','Costure passo a passo','Siga as videoaulas na ordem de cada etapa, tudo à mão.'),
        ('smile','Finalize sua peça','Capriche nos detalhes finais e veja sua boneca pronta.')]
aud = [('Quer começar do zero','Um passo a passo para dar seus primeiros pontos com calma.'),
       ('Procura uma atividade criativa','Reserve um momento para criar com as mãos e ver uma ideia ganhar forma.'),
       ('Já faz artesanato','Acrescente técnicas e modelos de bonecas de pano aos seus trabalhos.'),
       ('Quer fazer presentes únicos','Crie peças cheias de detalhes para filhos, netos e sobrinhos.'),
       ('Quer aprender no seu ritmo','Assista pelo celular e volte às aulas sempre que precisar.'),
       ('Pensa em vender suas bonecas','Crie peças próprias para oferecer às suas clientes.')]
bonus = [('100 Moldes Exclusivos','Uma coleção de 100 moldes para criar novas bonecas de pano.','Mais ideias para continuar criando.','/img/molde-2.jpg'),
         ('Mini curso de Amigurumi','Uma segunda técnica: bonequinhos de crochê fofos e muito procurados.','Mais variedade para o seu catálogo.','/img/amigurumi-1.webp'),
         ('7 Moldes de Roupinhas','Moldes de vestidos, macacões e acessórios para vestir suas bonecas.','Coleções completas com roupinhas.','/img/roupa-2.png')]
vital_items = [('+70 videoaulas + moldes','R$ 129'),('Acesso vitalício','R$ 27'),('Suporte VIP no WhatsApp + Grupo VIP','R$ 42'),
               ('Atualizações com novas aulas','R$ 27'),('Mini curso de Amigurumi','R$ 27'),('100 moldes exclusivos','R$ 17'),
               ('Planner + Aula e molde Vovô Gnomo','R$ 30'),('Certificado, apostilas e listas de fornecedores e materiais',''),
               ('7 moldes de roupinhas, Guia dos 5 mil mensais e bônus especiais','')]
basic_on = ['20 videoaulas','Garantia de 30 dias','Acesso por 1 ano']
basic_off = ['Mini curso de Amigurumi','Suporte VIP e Grupo VIP','100 moldes exclusivos','Certificado e apostilas','Atualizações com novas aulas','Bônus especiais']
depos = [('depo-1.jpeg',472,1024),('depo-2.webp',473,1024),('depo-3.jpeg',473,1024),('depo-4.webp',473,1024),('depo-5.webp',473,1024)]
moldes = ['molde-1.jpg','molde-2.jpg','molde-3.jpg','molde-4.jpg']
faq = [('Como funciona o curso?','É 100% online, com videoaulas que você assiste pelo celular, tablet ou computador, no seu ritmo e quantas vezes quiser.'),
       ('Como recebo o acesso?','Logo após a confirmação do pagamento, você recebe no seu e-mail o login e a senha da plataforma. Se tiver qualquer dificuldade, nosso suporte te ajuda.'),
       ('Preciso de máquina de costura?','Não. Todas as bonecas são costuradas à mão, com pontos simples que você aprende nas aulas.'),
       ('Nunca costurei. Vou conseguir?','Sim. O curso foi feito para iniciantes, sem nenhuma experiência com costura ou bonecas. Tudo é explicado do zero.'),
       ('Por quanto tempo terei acesso?','Depende do plano. No Plano Vitalício o acesso é para sempre e você ainda recebe as novas aulas que forem adicionadas. No Plano Básico o acesso é por 1 ano.'),
       ('Quais as formas de pagamento?','Cartão de crédito e PIX. Com PIX, o acesso é liberado em poucos minutos.'),
       ('Tem garantia?','Sim. Você pode pedir o reembolso de 100% em até 30 dias após a compra.')]

levar=[('Curso Bonecas de Pano','129,00'),('Acesso vitalício','27,00'),('Suporte VIP no WhatsApp','27,00'),('Grupo VIP','15,00'),('Atualizações de novas aulas','27,00'),('Mini curso de Amigurumis','27,00'),('100 moldes exclusivos','17,00'),('Planner','15,00'),('Aula + molde Vovô Gnomo','15,00'),('Lista de fornecedores de materiais','00,00')]
amis=[('amigurumi-1.webp','Amigurumi'),('amigurumi-2.webp','Amigurumi'),('amigurumi-3.webp','Amigurumi'),('amigurumi-4.webp','Amigurumi')]
def grid(items):
    return ''.join(f'<figure><img alt="{a}" loading="lazy" width="400" height="400" src="/img/{f}"></figure>' for f,a in items)

def btn(text, href='#oferta'):
    return f'<a class="btn" href="{href}">{text}{ARROW}</a>'

html = f'''<!doctype html>
<html lang="pt-BR">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1.0" />
    <title>Curso Bonecas de Pano da Mariana</title>
    <meta name="description" content="Mais de 70 videoaulas e moldes prontos para criar bonecas de pano do zero, à mão, sem máquina de costura." />
    <meta name="robots" content="noindex" />
    <meta name="theme-color" content="#3a1430" />
    <link rel="icon" href="data:image/svg+xml,<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 100 100'><text y='.9em' font-size='90'>🧵</text></svg>" />
    <link rel="preload" as="image" href="/img/hero.webp" fetchpriority="high" />
    <link rel="preload" as="font" type="font/woff2" href="/v2/fonts/fira-condensed-800.woff2" crossorigin />
    <link rel="preload" as="font" type="font/woff2" href="/v2/fonts/fira-sans-400.woff2" crossorigin />
    <!-- Rastreamento (Sentinel) -->
    <script>
    (function(s,e,n,t,i){{s[n]=s[n]||function(){{(s[n].q=s[n].q||[]).push(arguments)}};
    var js=e.createElement('script');js.async=1;js.src=t+'?tid='+i;
    e.head.appendChild(js)}})(window,document,'sentinel','https://trackk.bonecasdepano.com.br/api/t/tracker.js','3640a620-12ee-4666-8caf-b9c938386127');
    </script>
    <script src="https://www.painel.cyou/live.js" data-area="7a1853e57da383752dc1881b" async nowprocket></script>
    <link rel="stylesheet" href="/v2/app.css" />
    <link rel="stylesheet" href="/v2/extra.css" />
  </head>
  <body>
<main>
<section class="hero"><div class="content content--860 hero-flow">
  <p class="hero-pill"><span aria-hidden="true"></span>CURSO BONECAS DE PANO DA MARIANA</p>
  <h1>Aprenda a criar bonecas de pano do zero e dê forma às suas próprias peças.</h1>
  <div class="hero-media">{composition(eager=True)}</div>
  <p class="hero-sub">Com mais de 70 videoaulas e moldes prontos para imprimir, você segue cada etapa, dos materiais até a boneca pronta, mesmo que nunca tenha costurado.</p>
  <ul class="hero-bullets">{''.join(f'<li>{ic("check")}<span>{b}</span></li>' for b in hero_bullets)}</ul>
  {btn('QUERO VER AS BONECAS', '#previas')}
  <div class="avatar-proof"><p>Mais de 70 videoaulas, moldes prontos e certificado.</p></div>
</div></section>

<section class="section pain"><div class="content content--880 section-flow">
  <header class="section-title"><h2>Fazer bonecas de pano não precisa ser uma confusão.</h2></header>
  <div class="ornament" aria-hidden="true"><span></span></div>
  <div class="pain-grid">{''.join(f'<div class="pain-chip">{ic(i,18)}<span>{t}</span></div>' for i,t in pains)}</div>
  <p class="bridge">Quem termina uma boneca que ama aprende com <strong>um passo a passo claro, que dá para seguir do começo ao fim.</strong></p>
</div></section>

<section class="section section--tint gallery" id="previas"><div class="content content--1180 section-flow">
  <p class="gallery-cap">Acesso vitalício a mais de 70 videoaulas completas e detalhadas.</p>
  <div class="dolls-grid">{grid(dolls[:4])}</div>
  <p class="gallery-cap">roupinhas e sapatinhos...</p>
  <div class="dolls-grid">{grid(dolls[4:])}</div>
  <p class="gallery-cap gallery-cap--bonus">Fazendo sua inscrição no curso Bonecas de Pano, você receberá como bônus um mini curso de Amigurumis exclusivos.</p>
  <div class="dolls-grid dolls-grid--tall">{grid(amis)}</div>
  <div class="levar-box">
    <h2 class="levar-title">Você vai levar:</h2>
    <div class="levar">{''.join(f'<div class="levar-item"><span>{ic("check",16)}{n}</span><s>R$ {v}</s></div>' for n,v in levar)}</div>
    <div class="levar-total"><div>Valor total aproximado:</div><s>R$ 299,00</s></div>
  </div>
  <header class="section-title moldes-title"><h2>Moldes prontos para você imprimir</h2><p class="so-celular">← Arraste para o lado para ver mais →</p></header>
  <div class="rail-stage molde-rail">
    <button type="button" class="rail-arrow rail-arrow--left" aria-label="Ver moldes anteriores">{ic("left",22)}</button>
    <div class="rail" tabindex="0" aria-label="Moldes do curso">{''.join(f'<figure class="testimonial-card molde-card"><img alt="Molde demonstrativo {n+1}" loading="lazy" width="447" height="632" src="/img/{f}"></figure>' for n,f in enumerate(moldes))}</div>
    <button type="button" class="rail-arrow rail-arrow--right" aria-label="Ver próximos moldes">{ic("right",22)}</button>
  </div>
</div></section>

<section class="section mechanism"><div class="content content--1120 section-flow">
  <header class="section-title"><h2>Uma etapa clara para cada parte da sua boneca.</h2></header>
  <div class="mechanism-grid">{''.join(f'<article><span class="mechanism-icon">{ic(i,25)}</span><h3>{h}</h3><p>{p}</p></article>' for i,h,p in mech)}</div>
  <p class="mechanism-close">Você não precisa adivinhar a ordem. Abra a aula, separe o material e siga a etapa da vez.</p>
  {btn('VER TUDO O QUE ESTÁ INCLUSO')}
</div></section>

<section class="section mid-pitch"><div class="content content--1040 mid-pitch-grid">
  <div class="mid-pitch-media mid-pitch-media--generated"><img alt="Aula do curso passando no celular" loading="lazy" width="754" height="474" src="/v2/assets/phone-clase.webp"></div>
  <div class="mid-pitch-copy"><h2>Quantas vezes você deixou uma ideia de lado por não saber qual era o próximo passo?</h2><p>As aulas organizam o processo para você se concentrar em criar, da escolha do material ao acabamento final.</p>{btn('VER TUDO O QUE ESTÁ INCLUSO')}</div>
</div></section>

<section class="section audiences"><div class="content content--1040 section-flow">
  <header class="section-title"><h2>Este curso é para você se...</h2></header>
  <div class="audience-grid">{''.join(f'<article><span>{ic("check")}</span><div><h3>{h}</h3><p>{p}</p></div></article>' for h,p in aud)}</div>
</div></section>

<section class="section offer" id="oferta"><div class="content content--1120 section-flow">
  <header class="section-title"><h2>Escolha seu plano</h2><p>Pagamento único. Acesso liberado no seu e-mail logo após a compra.</p></header>
  <div class="pc-grid">
    <article class="pc pc--basic">
      <header class="pc-head">
        <p class="pc-tag">Plano Básico</p>
        <h3>Para conhecer o método</h3>
        <p class="pc-desc">O essencial para fazer sua primeira boneca.</p>
      </header>
      <div class="pc-price"><span class="pc-cur">R$</span><span class="pc-val">10</span></div>
      <p class="pc-note">Pagamento único · acesso por 1 ano</p>
      <button type="button" class="pc-btn pc-btn--ghost" id="btnBasico">Quero o Plano Básico</button>
      <div class="pc-sep"></div>
      <p class="pc-list-title">O que está incluso</p>
      <ul class="pc-list">{''.join(f'<li>{ic("check",16)}<span>{t}</span></li>' for t in basic_on)}{''.join(f'<li class="no">{ic("x",16)}<span>{t}</span></li>' for t in basic_off)}</ul>
    </article>
    <article class="pc pc--pro">
      <p class="pc-ribbon">⭐ Mais escolhido</p>
      <header class="pc-head">
        <p class="pc-tag">Plano Vitalício</p>
        <h3>Curso completo + todos os bônus</h3>
        <p class="pc-desc">Tudo o que você precisa para criar e vender suas bonecas.</p>
      </header>
      <p class="pc-from">De <s>R$ 299</s> por</p>
      <div class="pc-price"><span class="pc-cur">R$</span><span class="pc-val">37</span></div>
      <p class="pc-note">Pagamento único · <b>acesso vitalício</b></p>
      <p class="pc-save">Você economiza R$ 262</p>
      <a class="pc-btn" href="{CK_COMPLETO}">Quero o Plano Vitalício{ARROW}</a>
      <div class="pc-sep"></div>
      <p class="pc-list-title">O que está incluso</p>
      <ul class="pc-list">{''.join(f'<li>{ic("check",16)}<span>{t}</span>{f"<s>{p}</s>" if p else ""}</li>' for t,p in vital_items)}</ul>
    </article>
  </div>
  <div class="pc-trust"><span>{ic("shield",18)}Garantia de 30 dias</span><span>{ic("zap",18)}Acesso imediato no e-mail</span><span>{ic("card",18)}Cartão de crédito ou PIX</span></div>
</div></section>

<section class="section section--tint testimonials"><div class="content content--1180 section-flow">
  <header class="section-title"><h2>O que as alunas estão dizendo</h2><p>Mensagens reais que alunas do curso nos enviaram.</p></header>
  <div class="rail-stage testimonial-rail">
    <button type="button" class="rail-arrow rail-arrow--left" aria-label="Ver mensagens anteriores">{ic("left",22)}</button>
    <div class="rail" tabindex="0" aria-label="Mensagens de alunas">{''.join(f'<figure class="testimonial-card"><img alt="Mensagem de uma aluna do curso {n+1}" loading="lazy" width="{w}" height="{h}" src="/img/{f}"></figure>' for n,(f,w,h) in enumerate(depos))}</div>
    <button type="button" class="rail-arrow rail-arrow--right" aria-label="Ver próximas mensagens">{ic("right",22)}</button>
  </div>
</div></section>

<section class="section purchase-safety"><div class="content content--1000 safety-layout">
  <article class="guarantee-card">{ic("shield",34)}<h2>Garantia de 30 dias</h2><p>Se não ficar satisfeita com o conteúdo, é só pedir o reembolso de 100% em até 30 dias após a compra.</p></article>
  <div class="safety-cards">
    <article>{ic("card",22)}<div><h3>Compra segura</h3><p>O pagamento é processado na plataforma de checkout, por cartão ou PIX.</p></div></article>
    <article>{ic("mail",22)}<div><h3>Acesso por e-mail</h3><p>Você recebe seus dados de acesso assim que o pagamento é confirmado.</p></div></article>
  </div>
</div></section>

<section class="section section--tint access-steps"><div class="content content--980 section-flow">
  <header class="section-title"><h2>Como funciona depois da compra</h2></header>
  <div class="steps-grid">
    <article><span>1</span>{ic("card",22)}<h3>Faça sua compra</h3><p>Escolha cartão de crédito ou PIX no checkout.</p></article>
    <article><span>2</span>{ic("mail",22)}<h3>Receba seu acesso</h3><p>O login chega no seu e-mail logo após a confirmação.</p></article>
    <article><span>3</span>{ic("devices",22)}<h3>Comece a criar</h3><p>Assista pelo celular, tablet ou computador.</p></article>
  </div>
  {btn('VER OS PLANOS')}
</div></section>

<section class="section faq"><div class="content content--780 section-flow">
  <header class="section-title"><h2>Perguntas frequentes</h2></header>
  <div class="faq-list">{''.join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q,a in faq)}</div>
</div></section>

<section class="closing"><div class="content content--780 closing-inner">
  <p>COMECE A CRIAR NO SEU RITMO</p>
  <h2>Dê vida às suas <em>próprias bonecas de pano.</em></h2>
  {btn('VER OS PLANOS')}
  <small>Curso online · Garantia de 30 dias</small>
</div></section>
</main>
<footer class="footer"><div class="footer-inner"><p>Curso Bonecas de Pano.</p><p class="footer-legal">Os resultados dependem da prática e do processo de cada pessoa.</p><p>© 2026 Todos os direitos reservados.</p></div></footer>

<!-- Popup ao escolher o Básico -->
<div class="modal" id="modal" role="dialog" aria-modal="true" aria-labelledby="mTitulo">
  <div class="caixa">
    <button class="x" type="button" aria-label="Fechar" id="mFechar">×</button>
    <div class="alerta">🔥 OFERTA LIMITADA · SOMENTE AGORA</div>
    <h3 id="mTitulo">Espere! Antes de continuar…</h3>
    <div class="aviso">⚠️ Essa condição especial expira em:</div>
    <div class="tempo" id="tempo">05:00</div>
    <ul>
      <li>❌ O Básico não inclui o bônus dos 100 moldes</li>
      <li>❌ Nem as novas atualizações</li>
      <li>❌ Nem os materiais extras e bônus</li>
    </ul>
    <div>Tenha <b>tudo incluso + acesso vitalício</b></div>
    <div class="preco2">de <s>R$ 37</s> por apenas <b>R$ 27</b></div>
    <a class="btn" href="{CK_DOWNSELL}">QUERO O COMPLETO (R$ 27)</a>
    <div class="ou">ou</div>
    <a class="cont" href="{CK_BASICO}">Continuar no Básico (R$ 10)</a>
  </div>
</div>

<script>
/* Carrosséis: setas e arrastar com o mouse */
document.querySelectorAll('.rail-stage').forEach(function(st){{
  var r=st.querySelector('.rail');
  function passo(){{var c=r.querySelector('figure');return c?c.offsetWidth+24:300}}
  st.querySelector('.rail-arrow--left').addEventListener('click',function(){{r.scrollBy({{left:-passo(),behavior:'smooth'}})}});
  st.querySelector('.rail-arrow--right').addEventListener('click',function(){{r.scrollBy({{left:passo(),behavior:'smooth'}})}});
  var down=false,x0=0,s0=0,moveu=false;
  r.addEventListener('mousedown',function(e){{down=true;moveu=false;x0=e.pageX;s0=r.scrollLeft;r.style.scrollSnapType='none'}});
  addEventListener('mousemove',function(e){{if(!down)return;var d=e.pageX-x0;if(Math.abs(d)>5)moveu=true;r.scrollLeft=s0-d}});
  addEventListener('mouseup',function(){{if(down){{down=false;r.style.scrollSnapType=''}}}});
  r.addEventListener('dragstart',function(e){{e.preventDefault()}});
}});

/* Popup ao clicar no Básico */
var modal=document.getElementById('modal'),timer;
function abrir(){{
  modal.classList.add('on');
  var s=300,el=document.getElementById('tempo');
  clearInterval(timer);
  timer=setInterval(function(){{
    s=Math.max(0,s-1);
    el.textContent=String(Math.floor(s/60)).padStart(2,'0')+':'+String(s%60).padStart(2,'0');
    if(!s)clearInterval(timer);
  }},1000);
}}
function fechar(){{modal.classList.remove('on');clearInterval(timer)}}
document.getElementById('btnBasico').addEventListener('click',abrir);
document.getElementById('mFechar').addEventListener('click',fechar);
modal.addEventListener('click',function(e){{if(e.target===modal)fechar()}});
document.addEventListener('keydown',function(e){{if(e.key==='Escape')fechar()}});
</script>
  </body>
</html>
'''

base = os.path.dirname(os.path.abspath(__file__))
open(os.path.join(base, 'index.html'), 'w', encoding='utf-8').write(html)
# Página principal do domínio: mesma página, sem o noindex
principal = html.replace('    <meta name="robots" content="noindex" />\n', '')
open(os.path.join(base, '..', 'index.html'), 'w', encoding='utf-8').write(principal)
print('ok', len(html))
