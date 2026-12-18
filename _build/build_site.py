# Gera o portfólio de Lucas Sousa: index.html e case-<slug>.html em PT, EN (en/) e ES (es/),
# css/site.css, js/*.js, 404.html, robots.txt, sitemap.xml e as imagens de prévia.
# Uso (a partir de portfolio/): python _build/build_site.py
import re, shutil, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from i18n import TR, SAME, BOOK

HERE = Path(__file__).resolve().parent                 # _build/
ROOT = HERE.parent                                      # portfolio/
IDV = HERE / 'marca'                                    # símbolo ls_, favicons e imagem de prévia

# ------------------------------------------------------------------ configuração
SITE_URL = 'https://lucassousa.dev'   # domínio final, sem www (prévia de link no WhatsApp/LinkedIn usa a URL completa)
MSG_DIAG = 'Olá, Lucas! Vim pelo seu portfólio e quero agendar o diagnóstico gratuito. Meu projeto é: '
MSG_STARTUP = 'Olá, Lucas! Tenho uma startup/agência e quero conversar sobre um projeto.'
MSG_CONTATO = 'Olá, Lucas! Vim pelo seu portfólio.'
WHATSAPP = '5598987205917'
LINKEDIN = 'https://www.linkedin.com/in/lucasrdt/'
GITHUB = 'https://github.com/lucasrdt'
EMAIL = 'lucassousardt@gmail.com'

def wa_links(html):
    # link do WhatsApp já pronto no HTML (funciona mesmo sem JS); o site.js só repete a regra
    import re, urllib.parse
    return re.sub(r'href="#contato"((?:(?!>).)*?) data-wa="([^"]*)"',
                  lambda m: f'href="https://wa.me/{WHATSAPP}?text={urllib.parse.quote(m.group(2))}" target="_blank" rel="noopener"{m.group(1)} data-wa="{m.group(2)}"', html)

# Projetos reais. O primeiro aparece em destaque. Cada um gera case-<slug>.html.
# Prints em assets/projetos/<slug>-*.webp.
PROJETOS = [
    dict(n='01', slug='oab-ma',
         depo=('O Lucas desenvolveu o portal da Corregedoria-Geral da OAB-MA. Ganhamos um site que nossa equipe atualiza sozinha, um portal interno por subseções e uma área para advogados com assistente de honorários com IA e geração automática de documentos. <b>Trabalho cuidadoso, confiável e bem explicado do início ao fim.</b> Recomendamos.',
               'Corregedoria-Geral da OAB-MA', 'Cliente do portal'), nome='Portal da Corregedoria-Geral da OAB-MA', tipo='Sistema sob medida com IA',
         url='https://corregedoriageraloabma.com.br', cliente='Corregedoria-Geral da OAB Maranhão',
         stack='React, TypeScript, Supabase, Claude API',
         res='Site público, portal interno com quatro níveis de acesso e uma área para advogados com assistente de honorários com IA. A resposta sempre cita o item da tabela oficial.',
         seo_t='Portal da Corregedoria da OAB-MA com IA',
         desc='Portal da OAB-MA com assistente de honorários com IA que cita o item da tabela oficial, biblioteca de minutas e portal interno por subseção.',
         lede='Um site institucional, um portal interno para as subseções e uma área para advogados onde a IA responde quanto cobrar, citando o item da tabela oficial.',
         alt='Portal de Honorários da OAB-MA: campo de pergunta para a IA, atalhos para calculadora, tabela, minutas e calculadora de custos, e os números 31 áreas e 970 itens.',
         desafio=['A Corregedoria precisava de três coisas num lugar só: um site público com consulta de processos, um sistema interno em que cada subseção cadastrasse os próprios casos sem ver os das outras, e um jeito de o advogado achar o honorário certo numa tabela oficial de 970 itens.'],
         feito=['Uma plataforma em três partes, com todo o conteúdo editável por um painel, sem mexer no código.'],
         itens=[('Site público', 'Mapa do Maranhão com as subseções ativas, consulta de processos por categoria e comarca, equipe, cursos, eventos, artigos e contato direcionado por setor.'),
                ('Portal interno', 'Quatro papéis de acesso: admin, dev, presidente de subseção e usuário. O presidente cadastra os processos da sua subseção, e o admin vê e filtra todos.'),
                ('Assistente de honorários com IA', 'O advogado pergunta, por exemplo, "quanto cobrar por um divórcio consensual?" e recebe a resposta na hora, com o número do item da tabela.'),
                ('Biblioteca de minutas', '11 modelos, de procuração a contrato de honorários. O advogado descreve o caso em texto livre, a IA extrai nome, CPF, endereço e valores, e ele baixa o Word já preenchido.'),
                ('Calculadora de custos e hora técnica', 'Parte dos custos do escritório e das horas por tarefa, aplica os acréscimos e o imposto e mostra a conta passo a passo.')],
         decs=[('Testei antes de escolher a arquitetura da IA', 'Comparei uma busca híbrida (embeddings, busca textual e pgvector) com mandar a tabela inteira para o modelo, em 1.841 perguntas de teste. A tabela inteira acertou mais, 90,2% contra 86,6%, com tempo de resposta parecido. Ficou ela.'),
               ('IA que não inventa número', 'As regras do assistente obrigam a citar o item, proíbem criar valores e pedem esclarecimento quando a pergunta é vaga. Onde a conta precisa fechar, quem calcula é o código, não o modelo.'),
               ('Segurança no próprio banco', 'Cada usuário só enxerga o que o seu papel e a sua subseção permitem, com regras de Row Level Security no Postgres. A proteção não depende da tela esconder um botão.'),
               ('Custo e velocidade sob controle', 'A tabela fica guardada em cache no modelo por uma hora, o que barateia e acelera cada resposta. O texto aparece enquanto é escrito, sem tela de espera.')],
         stats=[('970', 'itens da tabela oficial que a IA consulta'), ('90,2%', 'de acerto em 1.841 perguntas de teste'),
                ('11', 'modelos de documento preenchidos pela IA'), ('4', 'níveis de acesso, isolados no banco')],
         gal=[('tabela', 'Tabela de honorários navegável: 31 áreas do Direito, filtro e busca com atalho de teclado.'),
              ('home', 'Site público da Corregedoria.'),
              ('login', 'Acesso restrito do portal interno.')]),
    dict(n='02', slug='ivaldo-praddo',
         depo=('O Lucas entregou um site profissional, com SEO que já trouxe resultado real, e <b>um painel que me deixou totalmente independente</b> pra atualizar o conteúdo sozinho. Recomendo sem hesitar.',
               'Ivaldo Praddo', 'Advogado e Administrador Judicial'), nome='Ivaldo Praddo, Administração Judicial', tipo='Site com painel próprio (CMS)',
         url='https://ajivaldopraddo.com.br', cliente='Ivaldo Praddo, administrador judicial (São Luís, MA)',
         stack='React, TypeScript, Supabase, Vercel',
         res='Site de um administrador judicial com painel próprio: ele publica artigos, casos e equipe sozinho, até importando do Word. O mesmo código já roda outros sites.',
         seo_t='Ivaldo Praddo: site com painel próprio',
         desc='Site de administrador judicial com painel próprio: artigos, casos e equipe editados pelo cliente. Um só código serve vários sites, cada um no seu domínio.',
         lede='Site institucional com painel próprio. O cliente atualiza tudo sozinho, e o mesmo código já roda outros sites, cada um no seu domínio.',
         alt='Site de Ivaldo Praddo: mapa do Brasil com os estados de atuação e os números do escritório.',
         desafio=['Conteúdo jurídico precisa de atualização frequente e de autoridade no Google. O cliente queria publicar artigos e atualizar os casos sem depender de programador.',
                  'E o site, feito em React, tinha que aparecer bem no Google e na prévia de link do WhatsApp, mesmo montando as páginas no navegador.'],
         feito=['Um site e um painel de administração feitos sob medida, sobre uma base que serve vários sites.'],
         itens=[('Painel completo', 'Identidade visual, cores, equipe, áreas de atuação, casos, empresas, depoimentos, perguntas frequentes, contato e imagens. As imagens são comprimidas para WebP no envio.'),
                ('Editor de artigos por blocos', 'Parágrafo, título, destaque, citação, lista e tabela, sem precisar de HTML. Um arquivo Word importado vira blocos sozinho.'),
                ('Artigos com autoridade', 'Cada artigo ganha a caixa "Sobre o autor", puxada do perfil da equipe, a lista de fontes consultadas e o aviso legal.'),
                ('Captação de contatos', 'Formulário que grava no banco, cliques no WhatsApp e no telefone medidos, e eventos de conversão no Google Analytics 4.'),
                ('LGPD', 'Banner de cookies ligado ao modo de consentimento do Google e política de privacidade.')],
         decs=[('Um código, vários sites', 'Cada site é uma configuração guardada no banco e escolhida pelo domínio de acesso. Um site novo nasce no botão "Novo site" do painel, sem copiar código. Hoje são 4 sites cadastrados.'),
               ('SEO sem servidor renderizando', 'Uma função na Vercel monta, por domínio e por página, o título, a descrição, a prévia para redes sociais e os dados estruturados para o Google. Ela também gera o sitemap de cada site.'),
               ('Autoridade para o Google', 'Cada autor tem página própria com o registro na OAB, o que mostra ao Google quem escreve cada artigo.'),
               ('Site leve para o visitante', 'O código do painel só carrega para quem entra nele. Quem visita o site baixa só o que vai usar.')],
         stats=[('4', 'sites rodando no mesmo código'), ('9', 'áreas editáveis no painel, do SEO à agenda')],
         gal=[('painel-sites', 'Painel: cada site é um cartão, com domínio, edição e verificação de DNS.'),
              ('painel-editor', 'Editor do site, em nove abas, da identidade visual à agenda.'),
              ('painel-noticias', 'Gestão de artigos por categoria.'),
              ('midia', 'Página Na Mídia, alimentada pelo painel.'),
              ('processo', 'Página de cada processo, com os documentos separados por tipo.'),
              ('admprobr', 'ADM PRO BR: outro site, mesmo código.')]),
    dict(n='03', slug='hora-verde',
         depo=[('Vamos usar esse projeto de inspiração para <b>fazer o São Luís Online melhor!</b>',
                'Secretário Municipal de Informação e Tecnologia', 'SEMIT, São Luís (MA), sobre o Hora Verde'),
               ('Uma ótima solução, de grande valor ambiental e social. <b>Com certeza vamos seguir adiante para desenvolvê-la para a nossa população.</b> Transformar dados que já existem em informação útil para o cidadão é exatamente o tipo de inovação que buscamos.',
                'Banca do governo de Santiago do Chile', 'Santiago, Chile, sobre o Hora Verde')], nome='Hora Verde', tipo='App e bot de WhatsApp', selo='Hackathon · demo no ar',
         url='https://lixonahora-api.fhp4rp.easypanel.host/?demo=lixonahora', url_txt='Abrir a demo', cta_txt='Abrir a demo',
         cliente_rot='Contexto', cliente='Hackathon São Luís do Futuro, desafio da Prefeitura de São Luís. Depois, apresentado a uma banca do governo do Chile e à SEMIT, em São Luís',
         stack='React, Node.js, Python, n8n e Evolution API',
         res='App que usa o GPS da frota para prever quando o caminhão do lixo passa em cada rua e avisa o morador, no app e no WhatsApp, quando faltam 20 minutos. Criado em um dia e meio de hackathon e apresentado ao governo do Chile e à SEMIT.',
         seo_t='Hora Verde: app e bot de WhatsApp',
         desc='App e bot de WhatsApp que usam o GPS da frota de São Luís para avisar a hora de pôr o lixo para fora. Apresentado ao governo do Chile e à SEMIT.',
         lede='O morador só sabia que a coleta passava "entre 19:00 e 02:47". O Hora Verde usa o GPS dos caminhões para prever a passagem em cada rua e avisar a hora certa de pôr o lixo para fora.',
         alt='Hora Verde: tela da rua com a coleta realizada às 07:31, as quatro fases da coleta e o mapa do bairro.',
         desafio=['Desafio 1 do Hackathon São Luís do Futuro, proposto pela Prefeitura: coleta inteligente. Hoje o morador só sabe que o caminhão passa "entre 19:00 e 02:47", e o lixo fica horas exposto na calçada.',
                  'Prever por bairro não resolve: na amostra de dados, 53 bairros recebem mais de um caminhão por dia.'],
         feito=['Um app que se instala no celular e um bot de WhatsApp, criados em cerca de um dia e meio sobre os dados de GPS da frota. Fui o desenvolvedor principal da equipe.'],
         itens=[('Previsão por rua', 'O app mostra quando o caminhão passa na rua do morador e avisa "pode colocar o lixo agora" quando faltam até 20 minutos.'),
                ('Coletado de verdade', 'Só aparece "coletado" quando o GPS registra uma parada de coleta, não só porque o caminhão passou pela rua. Depois o morador confirma com um toque.'),
                ('Bot de WhatsApp', 'O morador manda a localização ou o CEP e recebe o horário, o alerta de 20 minutos, a confirmação da coleta e o contato de catadores.'),
                ('Ecopontos e catadores', 'Mostra os ecopontos mais próximos, com rota, e liga quem separou recicláveis a catadores, numa lista ordenada pelo tempo até o compactador passar. Quem não tem celular se cadastra no balcão do ecoponto e recebe a lista impressa.')],
         decs=[('Uma regra só para o app e para o bot', 'Horários, fases da coleta e catadores ficam num núcleo em JavaScript puro, usado pela web e pela API. O n8n só leva as mensagens; quem decide é a API, com o mesmo contrato para o app e para o WhatsApp.'),
               ('GPS da frota virando previsão', 'Um script em Python transforma os pontos de GPS em passagens por rua. As fases saem desses dados: previsto, a caminho, chegando, na rua, coletado e passou sem coletar.'),
               ('Demo honesta', 'Tudo o que é simulado, como o relógio, o histórico e as ruas fora da amostra, aparece marcado na tela. App e bot leem o mesmo relógio, então o alerta chega no WhatsApp no mesmo instante em que o telão muda.'),
               ('Reservas sem conflito', 'Um catador por oferta e até 3 coletas abertas por vez, para ninguém sair para buscar o que outro já reservou.'),
               ('Um deploy só', 'O mesmo servidor Node entrega a API e o app, empacotado em Docker. 45 testes automatizados cobrem as regras.')],
         stats=[('1,5 dia', 'do zero ao MVP'), ('745', 'ruas com previsão própria'),
                ('39', 'caminhões nos dados da frota'), ('45', 'testes automatizados')],
         gal=[('inicio', 'Tela inicial: os caminhões na rua agora e ruas de exemplo para a demo.'),
              ('catador', 'Modo catador: recicláveis disponíveis, ordenados pelo tempo até o compactador passar.'),
              ('celular', 'No celular, o app se instala e funciona como aplicativo.')]),
    dict(n='04', slug='ferry-boat', nome='Ferry Boat SLZ', tipo='App mobile', selo='MVP',
         url='https://github.com/gustacg/ferry_boat_slz', url_rot='Código', url_txt='github.com/gustacg/ferry_boat_slz', cta_txt='Ver o código',
         cliente_rot='Contexto', cliente='MVP para as balsas de São Luís, apresentado a representantes de inovação do Porto do Itaqui',
         stack='React Native, Expo, TypeScript, PostgreSQL (Supabase)', feito_t='O que construímos',
         res='App de balsa com reserva de passagem e de veículo, fila digital com a posição de cada passageiro e embarque conferido por QR Code. Liderei o projeto e o desenvolvimento. Apresentado ao Porto do Itaqui.',
         seo_t='Ferry Boat SLZ: app de reserva de balsa',
         desc='App mobile de balsa: reserva de passagem e de veículo, fila digital e embarque por QR Code. MVP feito em equipe e apresentado ao Porto do Itaqui.',
         lede='Nas balsas de São Luís, o embarque ainda é no papel, chamando nome em voz alta. O Ferry Boat SLZ leva a passagem, a fila e a conferência do embarque para o celular.',
         alt='Ferry Boat SLZ: três telas do app, com os horários do dia e as vagas, o QR Code da passagem e o perfil do passageiro.',
         desafio=['Nas balsas de São Luís, o embarque ainda é no papel, chamando nome em voz alta.',
                  'E a capacidade de uma balsa não é uma contagem só: pedestre ocupa assento, veículo ocupa área do convés, e conferir o embarque pede um bilhete que não dê para duplicar.'],
         feito=['Um app com dois lados, o do passageiro e o do operador de embarque, feito em equipe. Liderei o projeto e programei junto com o time.'],
         itens=[('Horários e reserva', 'Saídas dos próximos cinco dias, com as vagas restantes e o aviso de poucas vagas. Pedestres e veículos entram na mesma compra, com validação de nome, CPF, placa e modelo, e a reserva trava se faltar assento ou área.'),
                ('Passagem com QR Code', 'Cada passagem tem um QR próprio e um número de bilhete. Uma compra em grupo mostra todas as passagens em sequência, na mesma tela.'),
                ('Fila digital', 'O passageiro vê a própria posição, quantos estão na frente e o tempo estimado, com atualização a cada 25 segundos. Idosos e PCD têm prioridade, depois crianças, estudantes e adultos.'),
                ('Cancelamento', 'Cancela uma passagem ou o pedido inteiro até um prazo mínimo antes da saída, e a vaga volta sozinha para a viagem.'),
                ('Painel e scanner do operador', 'O operador vê as viagens do dia com a lotação, inicia o embarque, marca a partida ou cancela a viagem. A câmera lê o QR e avisa se o bilhete é inválido, já foi usado, foi cancelado ou é de outra viagem.')],
         decs=[('Capacidade em três eixos', 'Pedestres, veículos e área do convés em metros quadrados. A tela de compra soma a área de cada veículo e bloqueia quando qualquer um dos três acaba.'),
               ('Preço numa tabela, não no código', 'Tarifa e área de cada categoria vêm do banco toda vez que a tela abre. Mudar o preço não pede uma versão nova do app.'),
               ('O banco garante as regras', 'Numeração do bilhete, código do QR e recontagem de vagas ficam em gatilhos no Postgres. Cancelar devolve a vaga sem o app fazer conta.'),
               ('Quem valida é o servidor', 'O scanner só lê o código. Quem decide se a passagem vale para aquela viagem é o banco, não o celular do operador.'),
               ('Cada perfil no seu lugar', 'Passageiro, operador e administrador. Depois do login, o app leva cada um para o seu lado: passageiro para as abas, operador para o painel de embarque.')],
         stats=[('9', 'módulos, do cadastro ao scanner'), ('3', 'eixos de capacidade: assentos, veículos e área'),
                ('25 s', 'para a fila se atualizar sozinha'), ('3', 'perfis de acesso')],
         gal=[('passageiro', 'Lado do passageiro: cadastro, minhas passagens e a escolha da fila.'),
              ('operador', 'Painel do embarcador: a lotação de cada viagem e a situação mudando de agendada para embarcando.')]),
]

# 9 páginas do livro do "Como trabalho" (ordem das células da grade final; as de 5 colunas são a 1, a 5 e a 9)
BOOK_SHOTS = ['oab-ma-capa', 'hora-verde-capa', 'ferry-boat-capa', 'hora-verde-celular', 'ivaldo-praddo-capa',
              'oab-ma-tabela', 'ivaldo-praddo-midia', 'ferry-boat-passageiro', 'ivaldo-praddo-admprobr']

FAQ = [
    ('Preço', 'Quanto custa um projeto?',
     ['Depende do que vai ser construído, e é para isso que serve o diagnóstico gratuito: eu entendo o projeto e te mando um plano com o valor fechado, por escrito.',
      'Você só decide depois de ver o plano.']),
    ('Prazo', 'Quanto tempo leva?',
     ['Depende do sistema. Uma landing page fica pronta bem antes de um sistema com login, painel e integrações.',
      'O prazo sai por escrito no plano, junto com o valor, e você acompanha o andamento toda semana.']),
    ('Sem ser técnico', 'Eu não entendo de tecnologia. Vou conseguir acompanhar?',
     ['Vai. Eu explico em linguagem de negócio, e você vê o projeto funcionando toda semana, não só no fim.']),
    ('Código', 'O código fica comigo?',
     ['Fica. Ele vai para o seu repositório, com documentação, e qualquer outro desenvolvedor consegue continuar.']),
    ('Depois', 'E depois que o projeto termina?',
     ['Fico disponível para ajustes pelo período combinado no plano. Depois disso, posso seguir com manutenção mensal ou novas funcionalidades, se fizer sentido para você.']),
    ('Distância', 'Você atende de outras cidades?',
     ['Sim. Todo o processo é online: chamadas, aprovações e entregas.']),
]

# Colmeia da stack: (nome, ícone em _build/icons/, q, r, profundidade). q/r são coordenadas axiais do favo (0,0 = centro).
STACK = [
    ('React', 'react', 0, 0, 1.0), ('TypeScript', 'typescript', -1, 0, 1.15), ('Vite', 'vite', 0, -1, .9),
    ('Tailwind', 'tailwindcss', 1, -1, 1.2), ('Supabase', 'supabase', 1, 0, .85), ('Node.js', 'nodedotjs', 0, 1, 1.1),
    ('Python', 'python', -1, 1, .95), ('Postgres', 'postgresql', 2, -1, 1.3), ('Deno', 'deno', 2, -2, 1.05),
    ('Vue.js', 'vuedotjs', -2, 1, 1.25), ('shadcn/ui', 'shadcnui', -2, 0, .9), ('Docker', 'docker', -1, 2, 1.2),
    ('Claude API', 'claude', 1, 1, .8), ('n8n', 'n8n', 2, 0, 1.15), ('WhatsApp API', 'whatsapp', -2, 2, 1.0),
    ('AWS', 'amazonwebservices', -1, -1, 1.1),
]
STACK_BLANK = [(1, -2, 1.4, ''), (3, -2, 1.8, ' hex--far'), (-3, 1, 2.0, ' hex--far'), (3, -1, 1.6, ' hex--far'), (-3, 2, 1.7, ' hex--far')]

# Hub de integrações: 3 cartões à esquerda (onde o cliente chega) e 3 à direita (onde vira trabalho).
HUB_ICO = {
    'zap': '<path d="M4.2 19.8l1.2-3.6A8 8 0 1 1 8.3 19l-4.1.8z"/><path class="ac" d="M9 12h.01M12 12h.01M15 12h.01" stroke-width="2.2"/>',
    'insta': '<rect x="3.5" y="3.5" width="17" height="17" rx="5"/><circle cx="12" cy="12" r="4"/><circle class="ac" cx="17" cy="7" r=".9" fill="currentColor" stroke="none"/>',
    'form': '<rect x="2.5" y="4" width="19" height="16" rx="3"/><path d="M2.5 8.5h19"/><path class="ac" d="M6 12.5h12M6 16h7"/>',
    'db': '<ellipse class="ac" cx="12" cy="6" rx="7.5" ry="2.8"/><path d="M4.5 6v6c0 1.55 3.36 2.8 7.5 2.8s7.5-1.25 7.5-2.8V6"/><path d="M4.5 12v6c0 1.55 3.36 2.8 7.5 2.8s7.5-1.25 7.5-2.8v-6"/>',
    'ia': '<path d="M11 3.5l1.9 5.1 5.1 1.9-5.1 1.9L11 17.5l-1.9-5.1L4 10.5l5.1-1.9z"/><path class="ac" d="M18 14.5l.8 1.9 1.9.8-1.9.8-.8 1.9-.8-1.9-1.9-.8 1.9-.8z" fill="currentColor" fill-opacity=".22"/>',
    'team': '<path d="M6 16.5V11a6 6 0 0 1 12 0v5.5l1.5 2h-15z"/><path class="ac" d="M10 21a2 2 0 0 0 4 0"/>',
}
HUB_L = [('zap', 'WhatsApp', 'Agente que atende, qualifica e agenda. <b>n8n + API oficial do WhatsApp</b>'),
         ('insta', 'Instagram', 'Direct e comentários entrando no mesmo fluxo.'),
         ('form', 'Site e formulários', 'Cada contato vira registro, sem planilha no meio.')]
HUB_R = [('db', 'Banco e painel', 'Tudo guardado, com login e permissão. <b>Supabase + Postgres</b>'),
         ('ia', 'IA aplicada', 'Lê, classifica e responde. Conta de número fica com o código. <b>Claude API</b>'),
         ('team', 'Sua equipe', 'Aviso na hora, onde ela já trabalha. <b>Teams + Power Automate</b>')]

# ------------------------------------------------------------------ CSS
base_css = (HERE / 'base.css').read_text(encoding='utf-8')   # tokens, masthead, menu, FAQ, rodapé e CTAs
assert '.mast__tab' in base_css and '.fq__card' in base_css and '.foot__shape' in base_css and '.chrome-cta__face' in base_css

SITE_CSS = r'''
/* ============================================================
   PORTFÓLIO LUCAS SOUSA (seções da página, sobre o base.css)
   ============================================================ */
.wordmark{font-size:15px;font-weight:600;text-transform:none;letter-spacing:-.015em;margin-right:0}
.glyph-ls{height:19px;width:auto;flex:none}
.mast__tab .glyph-ls{height:18px}
/* cursor do terminal: o mesmo da logo, piscando 530 ms aceso / 530 ms apagado */
.ls-cursor,.caret{animation:ls-blink 1.06s steps(1,end) infinite}
.caret{display:inline-block;width:.3em;height:.5em;margin-left:.1em;background:var(--amber);vertical-align:baseline}
@keyframes ls-blink{50%{opacity:0}}
.nw{white-space:nowrap}
/* rótulo de seção como comando */
.mark--cmd span{font-family:var(--mono);font-size:12.5px;font-weight:500;letter-spacing:0}
.mark--cmd span b{color:var(--amber);margin-right:8px}
.band--tight{padding-block:calc(var(--pad)*.42)}
.sect-head--left{align-items:flex-start;text-align:left;margin-inline:0}
.sect-head--left .mark{justify-content:flex-start}
/* hero */
.hero__h{font-size:clamp(2.75rem,6.6vw,6.25rem)}
.hero__brand{font-size:clamp(9rem,26vw,24rem)}
.hero__brand .hb-c{display:inline-block;width:.3em;height:.5em;margin-left:.06em;background:currentColor}
.trust{display:flex;flex-wrap:wrap;justify-content:center;gap:8px 22px;font-size:14px;color:var(--slate)}
.trust b{color:var(--bone);font-weight:500;font-variant-numeric:tabular-nums}
.trust span+span::before{content:"";display:inline-block;width:3px;height:3px;border-radius:50%;background:var(--pewter);margin:0 22px 3px 0;vertical-align:middle}
.ico{width:18px;height:18px;flex:none}
.chrome-cta .ico{color:#b6b2a8;transition:color .22s}
.chrome-cta:focus-visible .ico,.chrome-cta:hover .ico{color:var(--amber-hi)}
/* marquee de serviços */
.marq__track span{opacity:.42}
/* projetos */
.projs{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:var(--gap)}
.projs--duo{grid-template-columns:repeat(2,minmax(0,1fr))}
.proj{position:relative;display:flex;flex-direction:column;gap:18px;padding:14px 14px 24px;border:1px solid var(--hair);border-radius:var(--radius-lg);background:var(--ink-raised);background-image:var(--noise);background-size:160px 160px;background-blend-mode:overlay;transition:border-color var(--dur) var(--ease)}
.proj::before{content:"";position:absolute;top:0;left:14%;right:14%;height:1px;z-index:3;background:linear-gradient(90deg,transparent,rgba(255,255,255,.62),transparent);opacity:.5;transition:opacity var(--dur) var(--ease),left var(--dur-slow) var(--ease),right var(--dur-slow) var(--ease)}
.proj:hover,.proj:focus-within{border-color:var(--hair-strong)}
.proj:hover::before,.proj:focus-within::before{opacity:1;left:0;right:0}
.proj__img{position:relative;aspect-ratio:16/10;border-radius:10px;overflow:hidden;border:1px solid var(--hair);background:radial-gradient(ellipse 70% 80% at 50% 120%,rgba(201,162,39,.16),transparent 70%),linear-gradient(90deg,rgba(255,255,255,.045) 1px,transparent 1px) 0 0/calc(100%/8) 100%,var(--ink)}
.proj__img img{width:100%;height:100%;object-fit:cover;transition:transform var(--dur-slow) var(--ease)}
.proj:hover .proj__img img{transform:scale(1.025)}
.proj__ph{position:absolute;inset:0;display:grid;place-items:center;font:500 12.5px var(--mono);color:#5d5d64}
.proj__n{position:absolute;left:18px;bottom:10px;font-size:clamp(3rem,6vw,5.5rem);font-weight:600;letter-spacing:-.06em;line-height:1;color:rgba(255,255,255,.06)}
.proj__body{display:flex;flex-direction:column;gap:10px;padding-inline:10px}
.proj__meta{font-size:13px;color:var(--slate);display:flex;flex-wrap:wrap;gap:4px 10px}.proj__meta span{white-space:nowrap}
.proj__meta span+span::before{content:"·";margin-right:10px;opacity:.6}
.proj__t{font-size:clamp(1.25rem,1.8vw,1.5rem);font-weight:600;letter-spacing:-.03em;line-height:1.15;color:var(--bone)}
.proj__r{font-size:15.5px;line-height:1.5;color:var(--slate)}
.proj__go{margin-top:6px;align-self:flex-start;font-size:14.5px}
.proj--hero{grid-column:1/-1;display:grid;grid-template-columns:minmax(0,7fr) minmax(0,5fr);align-items:center;gap:clamp(20px,3vw,44px);padding:14px clamp(14px,2vw,28px) 14px 14px}
.proj--hero .proj__img{aspect-ratio:16/10}
a.proj__img{display:block}
.proj--flip{grid-template-columns:minmax(0,5fr) minmax(0,7fr);padding:14px 14px 14px clamp(14px,2vw,28px)}
.proj--flip .proj__img{order:2}
.proj--hero .proj__t{font-size:clamp(1.75rem,2.8vw,2.5rem);letter-spacing:-.04em}
.proj--hero .proj__r{font-size:clamp(1.05rem,1.3vw,1.2rem)}
/* serviços */
.servs{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:var(--gap)}
.serv{display:flex;flex-direction:column;gap:14px}
.serv__n{font:500 12.5px var(--mono);color:var(--amber)}
.serv__t{font-size:20px;font-weight:600;letter-spacing:-.025em;line-height:1.2;color:var(--bone)}
.serv__d{font-size:15px;line-height:1.55;flex:1}
.serv .tlink{align-self:flex-start;font-size:14px}
.aside-line{margin:clamp(28px,3vw,40px) auto 0;text-align:center;max-width:none;font-size:16px}
.aside-line .tlink{margin-left:6px}
/* processo */
.proc{display:grid;grid-template-columns:minmax(0,5fr) minmax(0,7fr);gap:clamp(28px,5vw,80px);align-items:start}
.proc__h{position:sticky;top:120px;display:flex;flex-direction:column;gap:22px}
.proc__h .tier__list{margin-top:10px;font-size:15px}
.proc__h .tier__list li{color:var(--slate)}
.step__t{font-size:clamp(1.2rem,1.6vw,1.4rem)}
.step__n{color:var(--amber)}
/* seletor de idioma */
.lang{display:flex;align-items:center;gap:2px;height:var(--barH);margin-left:clamp(10px,1.2vw,18px);flex:none}
.lang a{font-size:12px;font-weight:500;letter-spacing:.06em;color:var(--slate);padding:6px 6px;border-radius:6px;transition:color var(--dur) var(--ease)}
.lang a:hover{color:var(--bone)}
.lang a[aria-current]{color:var(--bone);background:rgba(255,255,255,.07)}
@media (max-width:860px){.lang{margin-left:auto;margin-right:10px}}
/* processo: livro 3D (js/book.js). Sem WebGL/celular: etapas + grade de prints */
.pin-frame{position:relative}
#stage{display:none}
#gl{display:block}
.pin-inner{max-width:var(--shell);margin-inline:auto;padding-inline:var(--gutter)}
.pin-head{display:flex;flex-direction:column;align-items:center;gap:18px;text-align:center;margin-bottom:clamp(32px,4vw,56px)}
.pin-rig,.pin-rail{display:none}
.beats{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:var(--gap)}
.beat{padding:22px 24px 24px;border:1px solid var(--hair);border-radius:var(--radius-lg);background:var(--ink-raised)}
.beat__n{display:block;font-size:12px;letter-spacing:.16em;font-weight:500;color:var(--amber);margin-bottom:10px;font-variant-numeric:tabular-nums}
.beat h3{font-size:clamp(1.3rem,1.9vw,1.7rem);color:var(--bone);letter-spacing:-.035em;line-height:1.08;font-weight:600;margin:0 0 10px}
.beat p{font-size:16px;line-height:1.55;margin:0}
.plate{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:12px;margin-bottom:clamp(28px,3vw,44px)}
.pv{position:relative;aspect-ratio:400/272;background:var(--ink-raised);border:1px solid var(--hair);border-radius:12px;overflow:hidden}
.pv img{display:block;width:100%;height:100%;object-fit:cover;object-position:50% 0}
.proc-after{padding-top:clamp(36px,4vw,56px)}
.proc-after .tier__list{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:var(--gap);font-size:15px}
html.book-on .proc-book{padding-top:0}
html.book-on .pin-frame{height:100vh;height:100svh;overflow:hidden}
html.book-on #stage{display:block;position:absolute;top:0;left:0;z-index:0;pointer-events:none;isolation:isolate}
html.book-on #stage::before{content:"";position:absolute;inset:0;z-index:-1;background:radial-gradient(ellipse 44% 40% at 50% 47%,rgba(160,166,180,.11),rgba(80,84,96,.05) 48%,transparent 76%)}
html.book-on .pin-inner{position:relative;z-index:1;height:100%}
html.book-on .pin-head{position:absolute;top:104px;left:var(--gutter);right:var(--gutter);margin:0}
html.book-on .pin-head .mark{display:none}
html.book-on .pin-head .d2{font-size:clamp(2rem,3.4vw,3rem)}
html.book-on .pin-rig{display:block;position:absolute;pointer-events:none;left:var(--gutter);right:var(--gutter);top:178px;bottom:186px}
.brackets{position:absolute;inset:0}
.brackets i{position:absolute;width:16px;height:16px;border:1px solid var(--hair-strong)}
.brackets i:nth-child(1){top:0;left:0;border-right:0;border-bottom:0}
.brackets i:nth-child(2){top:0;right:0;border-left:0;border-bottom:0}
.brackets i:nth-child(3){bottom:0;left:0;border-right:0;border-top:0}
.brackets i:nth-child(4){bottom:0;right:0;border-left:0;border-top:0}
html.book-on .pin-rail{display:flex;gap:14px;position:absolute;z-index:2;pointer-events:none;left:calc(var(--gutter) - 34px);top:50%;transform:translateY(-50%)}
.pin-rail__line{position:relative;width:1px;background:var(--hair);flex:0 0 1px}
.pin-rail__line i{position:absolute;left:0;top:0;width:100%;height:100%;transform:scaleY(0);transform-origin:top;will-change:transform;background:linear-gradient(180deg,rgba(255,255,255,.35),var(--bone))}
.pin-steps{list-style:none;margin:0;padding:0;display:flex;flex-direction:column;gap:clamp(30px,5.4vh,58px)}
.pin-step{display:flex;gap:11px;align-items:baseline;opacity:.3;transition:opacity var(--dur) var(--ease)}
.pin-step.is-on{opacity:1}
.pin-step b{font-size:10.5px;letter-spacing:.16em;font-weight:500;color:var(--slate);font-variant-numeric:tabular-nums}
.pin-step.is-on b{color:var(--amber)}
.pin-step span{font-size:14px;line-height:1.3;color:var(--bone);white-space:nowrap}
html.book-on .beats{position:absolute;left:50%;bottom:40px;transform:translateX(-50%);display:block;width:min(92%,600px);text-align:center}
html.book-on .beat{position:absolute;bottom:0;left:0;width:100%;padding:20px 28px 22px;background:rgba(0,0,0,.74)}
html.book-on .beat[data-beat="0"]{position:relative}
html.book-on .beat__n{margin-bottom:8px}
html.book-on .beat p{max-width:52ch;margin-inline:auto}
html.book-on .plate{position:absolute;top:180px;bottom:216px;height:-moz-fit-content;height:fit-content;margin:auto 0;left:50%;transform:translateX(-50%);width:min(calc(100% - var(--gutter)*2),760px,calc((100vh - 410px)*1.45));gap:14px}
html.book-on .plate .pv{will-change:transform,opacity}
@media (min-height:780px){
  html.book-on .plate{grid-template-columns:repeat(12,minmax(0,1fr));width:min(calc(100% - var(--gutter)*2),760px,calc((100vh - 396px)*1.13))}
  html.book-on .plate .pv:nth-child(1){grid-column:span 5;align-self:start}
  html.book-on .plate .pv:nth-child(2){grid-column:span 4;align-self:end}
  html.book-on .plate .pv:nth-child(3){grid-column:span 3;align-self:center}
  html.book-on .plate .pv:nth-child(4){grid-column:span 3;align-self:end}
  html.book-on .plate .pv:nth-child(5){grid-column:span 5;align-self:start}
  html.book-on .plate .pv:nth-child(6){grid-column:span 4;align-self:center}
  html.book-on .plate .pv:nth-child(7){grid-column:span 4;align-self:center}
  html.book-on .plate .pv:nth-child(8){grid-column:span 3;align-self:start}
  html.book-on .plate .pv:nth-child(9){grid-column:span 5;align-self:end}
}
@media (max-width:1180px){html.book-on .pin-rail{display:none}}
@media (max-width:860px){
  .beats{grid-template-columns:minmax(0,1fr)}
  .plate{grid-template-columns:none;grid-auto-flow:column;grid-auto-columns:80%;overflow-x:auto;scroll-snap-type:x mandatory;overscroll-behavior-x:contain;margin-inline:calc(var(--gutter) * -1);padding:0 var(--gutter) 8px;scroll-padding-inline:var(--gutter)}
  .pv{scroll-snap-align:start}
  .proc-after .tier__list{grid-template-columns:minmax(0,1fr)}
}
/* diagnóstico */
.diag{display:grid;grid-template-columns:minmax(0,6fr) minmax(0,5fr);gap:clamp(28px,5vw,72px);align-items:center;padding:clamp(28px,4.4vw,64px)}
.diag__copy{display:flex;flex-direction:column;gap:22px;align-items:flex-start}
.diag__fine{font-size:14px;max-width:46ch}
.diag .tier{background-color:#101014}
.diag .tier__n{font-size:clamp(1.2rem,1.6vw,1.4rem)}
.diag .tier__list{font-size:15.5px;gap:16px;padding-top:22px;border-top:1px solid var(--hair)}
.diag .tier__list b{display:block;color:var(--bone);font-weight:500;margin-bottom:2px}
.tier__p small{font-size:.42em;color:var(--slate);letter-spacing:-.01em;font-weight:500;margin-left:6px}
/* depoimentos */
.quotes{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:clamp(24px,3vw,44px)}
.quote{max-width:none;padding-top:24px;display:flex;flex-direction:column;gap:22px}
.quote blockquote{font-size:clamp(1.15rem,1.5vw,1.35rem);line-height:1.38;flex:1}
.quote blockquote b{font-weight:500;color:var(--bone);background:linear-gradient(transparent 62%,rgba(201,162,39,.22) 62%)}
.quote figcaption{display:flex;align-items:center;gap:14px}
.quote__ph{width:44px;height:44px;flex:none;border-radius:50%;background:var(--pewter);border:1px solid var(--hair-strong)}
.quote figcaption img{width:44px;height:44px;border-radius:50%;object-fit:cover}
.quote figcaption b{display:block;color:var(--bone);font-weight:500}
.case-quote{padding-top:0}
.quotes--one{grid-template-columns:minmax(0,1fr);max-width:820px;margin-inline:auto;text-align:center}
.quotes--one .quote blockquote{font-size:clamp(1.35rem,2.2vw,1.85rem);line-height:1.34;max-width:none;margin-inline:auto;text-align:center;text-wrap:balance}
.quotes--one .quote figcaption{justify-content:center;text-align:center}
.case-quote+.case-quote{margin-top:clamp(28px,3vw,40px);padding-top:clamp(28px,3vw,40px);border-top:1px solid var(--hair)}
/* carrossel de depoimentos */
.qmq{overflow:hidden;padding-block:4px;-webkit-mask-image:linear-gradient(90deg,transparent,#000 7%,#000 93%,transparent);mask-image:linear-gradient(90deg,transparent,#000 7%,#000 93%,transparent)}
.qmq__track{display:flex;width:max-content;animation:qmq var(--qmq-dur,60s) linear infinite}
.qmq:hover .qmq__track,.qmq:focus-within .qmq__track,.qmq.is-paused .qmq__track{animation-play-state:paused}
@keyframes qmq{to{transform:translateX(-50%)}}
.qmq__set{display:flex;align-items:stretch;gap:20px;padding:0 20px 0 0;margin:0;list-style:none}
.qmq__set>li{display:flex}
.qmq .quote{width:clamp(300px,31vw,440px);padding:30px 30px 26px;gap:26px;border:1px solid var(--hair);border-radius:18px;background:linear-gradient(180deg,rgba(255,255,255,.035),rgba(255,255,255,.01));transition:border-color var(--dur) var(--ease)}
.qmq .quote:hover{border-color:rgba(201,162,39,.4)}
.qmq .quote::before{content:"";position:static;transform:none;transition:none;flex:none;display:block;width:26px;height:20px;background:var(--amber);-webkit-mask:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 26 20'%3E%3Cpath d='M0 20V12Q0 3 9 0l1.5 2.6Q5.6 4.6 5.4 9H10v11zm15 0V12q0-9 9-12l1.5 2.6Q20.6 4.6 20.4 9H25v11z'/%3E%3C/svg%3E") center/contain no-repeat;mask:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 26 20'%3E%3Cpath d='M0 20V12Q0 3 9 0l1.5 2.6Q5.6 4.6 5.4 9H10v11zm15 0V12q0-9 9-12l1.5 2.6Q20.6 4.6 20.4 9H25v11z'/%3E%3C/svg%3E") center/contain no-repeat;opacity:.85}
.qmq .quote blockquote{font-size:clamp(1.02rem,1.15vw,1.14rem);line-height:1.5;color:var(--slate)}
.qmq .quote--short blockquote{font-size:clamp(1.35rem,1.9vw,1.7rem);line-height:1.28;letter-spacing:-.015em;color:var(--bone)}
.qmq .quote figcaption{font-size:14px;line-height:1.4;color:var(--slate);padding-top:18px;border-top:1px solid var(--hair)}
.qmq__ctl{display:flex;justify-content:center;margin-top:22px}
.qmq__btn{display:grid;place-items:center;width:40px;height:40px;border-radius:50%;border:1px solid var(--hair-strong);color:var(--slate);transition:color var(--dur-fast) var(--ease),border-color var(--dur-fast) var(--ease)}
.qmq__btn:hover,.qmq__btn:focus-visible{color:var(--bone);border-color:rgba(201,162,39,.5)}
.qmq__btn svg{width:16px;height:16px;fill:none;stroke:currentColor;stroke-width:2;stroke-linecap:round;stroke-linejoin:round}
.qmq__btn .i-play{fill:currentColor;stroke:none}
.qmq__btn .i-play,.qmq__btn[aria-pressed="true"] .i-pause{display:none}
.qmq__btn[aria-pressed="true"] .i-play{display:block}
@media (max-width:640px){.qmq .quote{width:82vw;padding:24px 22px 22px}.qmq__set{gap:14px;padding-right:14px}}
@media (prefers-reduced-motion:reduce){.qmq__track{animation:none}.qmq{overflow-x:auto;scroll-snap-type:x mandatory;-webkit-mask-image:none;mask-image:none;padding-inline:var(--gutter)}.qmq__set>li{scroll-snap-align:start}.qmq__set[aria-hidden]{display:none}.qmq__ctl{display:none}}
/* FAQ: deck de fichas */
.fq-deck{margin-top:0}
.fq__a p+p{margin-top:-10px}
/* rodapé */
.foot__acts{display:flex;flex-wrap:wrap;gap:12px;margin-top:clamp(24px,3vw,34px)}
.foot__stmt{max-width:22ch}
.foot__lede{margin-top:14px;font-size:16px;max-width:40ch}
/* case */
.case-hero{padding:clamp(150px,16vw,200px) 0 clamp(40px,5vw,64px)}
.case-hero .crumbs{margin-bottom:26px}
.case-hero .d2{max-width:18ch}
.case-hero .lede{margin-top:20px}
.meta{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:var(--gap);margin-top:clamp(36px,4vw,56px)}
.meta div{border-top:1px solid var(--hair);padding-top:14px}
.meta dt{font-size:13px;color:var(--slate)}
.meta dd{margin:4px 0 0;color:var(--bone);font-size:16px}
.case-cover{aspect-ratio:16/8;border-radius:var(--radius-lg)}
.case-cover img{object-position:50% 0}
.meta dd{overflow-wrap:anywhere}
.case-sec__b .decs{margin-top:4px}
.case-sec.case-sec--gal{grid-template-columns:minmax(0,1fr);gap:clamp(20px,3vw,36px)}
.shots{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:clamp(18px,2.4vw,32px) var(--gap);align-items:start}
.shot{margin:0}
.shot img{display:block;width:100%;height:auto;border-radius:10px;border:1px solid var(--hair)}
.shot figcaption{margin-top:12px;font-size:14.5px;line-height:1.5;color:var(--slate)}
.case-sec{display:grid;grid-template-columns:minmax(0,4fr) minmax(0,8fr);gap:clamp(24px,5vw,80px);padding-block:clamp(40px,5vw,64px);border-top:1px solid var(--hair)}
.case-sec h2{font-size:20px;font-weight:600;letter-spacing:-.025em;color:var(--bone);line-height:1.2}
.case-sec h2 span{display:block;font:500 12.5px var(--mono);color:var(--amber);margin-bottom:10px;letter-spacing:0}
.case-sec__b{display:flex;flex-direction:column;gap:18px;font-size:clamp(1.05rem,1.3vw,1.2rem);line-height:1.6}
.decs{display:flex;flex-direction:column}
.decs li{padding:18px 0;border-top:1px solid var(--hair);font-size:16px}
.decs li:first-child{border-top:0;padding-top:0}
.decs b{display:block;color:var(--bone);font-weight:500;margin-bottom:4px}
.case-sec .stats{grid-template-columns:repeat(2,minmax(0,1fr))}
.case-sec .stat__v{color:var(--bone)}
.case-cta{display:flex;flex-direction:column;align-items:center;text-align:center;gap:22px;padding:clamp(40px,6vw,80px) clamp(22px,4vw,56px)}
.case-cta .hero__acts{margin-top:6px}
.next{display:flex;justify-content:space-between;align-items:center;gap:20px;padding-block:28px;border-block:1px solid var(--hair);margin-top:clamp(56px,6vw,90px)}
.next__t{font-size:clamp(1.25rem,2vw,1.75rem);font-weight:600;letter-spacing:-.03em;color:var(--bone)}
.next span{font-size:13px}
/* entrada ao rolar */
.js .rv{opacity:0;transform:translateY(22px);transition:opacity .9s var(--ease),transform .9s var(--ease)}
.js .rv.is-in{opacity:1;transform:none}
/* stack (colmeia) e integrações (hub): ajustes ao conteúdo do portfólio */
.hex svg{fill:currentColor}
.hive:not(.is-live) .hive__fog i{animation-play-state:paused}
.hive__cap{z-index:3}
.hub__card{cursor:default}
.hub__card .hub__d b{font-weight:500;color:rgba(255,255,255,.78)}
.orb__u .glyph-ls{width:50%;height:auto;display:block;overflow:visible;filter:drop-shadow(0 10px 16px rgba(0,0,0,.7))}
.hub__cap b{display:block;color:var(--bone);font-weight:500}
/* responsivo do portfólio */
.fq__next{text-align:left}
.foot__fine{max-width:none}
@media (max-width:1024px){.servs{grid-template-columns:repeat(2,minmax(0,1fr))}.quotes{grid-template-columns:minmax(0,1fr);max-width:640px;margin-inline:auto}}
@media (max-width:860px){
  .hero__acts{align-self:stretch;flex-direction:column;align-items:stretch;gap:14px}
  .hero__acts .chrome-cta,.hero__acts .beam-cta{width:100%}
  .hero__acts .chrome-cta__face{width:100%;justify-content:center}
  .projs{grid-template-columns:minmax(0,1fr)}
  .proj--hero{grid-template-columns:minmax(0,1fr);padding:14px 14px 24px}
  .proj--flip .proj__img{order:0}
  .shots{grid-template-columns:minmax(0,1fr)}
  .proc,.diag,.case-sec{grid-template-columns:minmax(0,1fr)}
  .proc__h{position:static}
  .tiers{grid-template-columns:minmax(0,1fr)}
  .foot__top{grid-template-columns:minmax(0,1fr)}
  .meta{grid-template-columns:repeat(2,minmax(0,1fr));row-gap:22px}
  .diag .chrome-cta{width:100%}.diag .chrome-cta__face{width:100%;justify-content:center}
  .trust span+span::before{display:none}
  .trust{flex-direction:column;align-items:center;gap:6px}
  .hive{--hw:clamp(64px,22vw,120px);margin-inline:calc(var(--gutter) * -1)}.hive__stage{height:calc(var(--hw) * 4.15 + 52px)}.hive__comb{top:52px}.hive__sun{top:calc(50% + 26px)}
  .hive__hint{padding-inline:var(--gutter)}
  .fq__next{display:block;line-height:1.5}
  .fq__next b{display:block}
}
@media (max-width:640px){.servs{grid-template-columns:minmax(0,1fr)}.step{grid-template-columns:minmax(0,1fr);gap:10px}.hero{padding-top:140px}.next{flex-direction:column;align-items:flex-start}}
@media (prefers-reduced-motion:reduce){.ls-cursor,.caret{animation:none}.js .rv{opacity:1;transform:none;transition:none}}
'''

# ------------------------------------------------------------------ JS
base_js = (HERE / 'base.js').read_text(encoding='utf-8')     # contorno com aba, masthead, menu, FAQ e rodapé
assert 'contorno com aba' in base_js and 'FAQ em fichas' in base_js
SITE_JS = '''// Portfólio Lucas Sousa. Masthead, menu, FAQ, rodapé, colmeia e hub.
(() => {
  /* ---------- CONFIGURAÇÃO: WhatsApp ---------- */
  const WHATSAPP = '__WHATSAPP__';   // vem de WHATSAPP no build_site.py
  document.querySelectorAll('[data-wa]').forEach(a => {
    a.href = 'https://wa.me/' + WHATSAPP + (a.dataset.wa ? '?text=' + encodeURIComponent(a.dataset.wa) : '');
    a.target = '_blank';
    a.rel = 'noopener';
  });

  const $ = id => document.getElementById(id);
  const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const yr = $('year'); if (yr) yr.textContent = new Date().getFullYear();

''' + base_js + '''

''' + (Path(__file__).parent / 'comp-hive.js').read_text(encoding='utf-8') + '\n' + (Path(__file__).parent / 'comp-hub.js').read_text(encoding='utf-8') + '''
  /* ---------- medidas: carga, fontes e redimensionamento ---------- */
  const remeasure = () => { mastMorph.measure(); drawMast(); layoutFaq(); drawFoot(); hub.measure(); };
  remeasure();
  let resizeT;
  addEventListener('resize', () => { clearTimeout(resizeT); resizeT = setTimeout(remeasure, 160); });
  addEventListener('load', remeasure);
  if (document.fonts && document.fonts.ready) document.fonts.ready.then(remeasure);

  /* ---------- hero: lâmpada e "ls" aceso seguem o ponteiro ---------- */
  const hero = document.querySelector('.hero'), brand = $('heroBrand');
  if (hero && brand && !reduce && matchMedia('(hover: hover)').matches) {
    hero.addEventListener('pointermove', e => {
      const r = hero.getBoundingClientRect(), b = brand.getBoundingClientRect();
      hero.style.setProperty('--lx', (e.clientX - r.left) + 'px');
      hero.style.setProperty('--ly', (e.clientY - r.top) + 'px');
      brand.style.setProperty('--bx', (e.clientX - b.left) + 'px');
      brand.style.setProperty('--by', (e.clientY - b.top) + 'px');
      hero.classList.add('is-lit');
    });
    hero.addEventListener('pointerleave', () => hero.classList.remove('is-lit'));
  }

  /* ---------- entrada dos blocos ao rolar ---------- */
  const rv = document.querySelectorAll('.rv');
  if (reduce || !('IntersectionObserver' in window)) rv.forEach(el => el.classList.add('is-in'));
  else {
    const io2 = new IntersectionObserver(es => es.forEach(en => {
      if (en.isIntersecting) { en.target.classList.add('is-in'); io2.unobserve(en.target); }
    }), { rootMargin: '0px 0px -8% 0px' });
    rv.forEach(el => io2.observe(el));
  }
})();
'''
CTA_JS = (HERE / 'cta-metal.js').read_text(encoding='utf-8').strip() + '\n'

# ------------------------------------------------------------------ HTML: peças comuns
def svg_file(p, cls, cursor=True):
    s = (IDV / p).read_text(encoding='utf-8').strip()
    s = re.sub(r'<style>.*?</style>', '', s)
    if cursor: s = s.replace('<rect ', '<rect class="ls-cursor" ', 1)
    return s.replace('<svg ', f'<svg class="{cls}" aria-hidden="true" focusable="false" ', 1)

MARK = svg_file('simbolo-negativo.svg', 'glyph-ls')
CHAT = ('<svg class="ico" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linejoin="round" aria-hidden="true" focusable="false">'
        '<path d="M4.2 19.8l1.2-3.6A8 8 0 1 1 8.3 19l-4.1.8z"/><path d="M9 10.5h6M9 13.5h3.5" stroke-linecap="round"/></svg>')

def chrome(label, msg, extra=''):
    return (f'<a class="chrome-cta" href="#contato" data-chrome data-wa="{msg}"{extra}><canvas class="chrome-cta__metal" aria-hidden="true"></canvas>'
            f'<span class="chrome-cta__face">{CHAT}<span>{label}</span></span></a>')
def beam(label, href):
    ext = ' target="_blank" rel="noopener"' if href.startswith('http') else ''
    return (f'<a class="beam-cta" href="{href}"{ext}><span class="beam-cta__beam" aria-hidden="true"></span>'
            f'<span class="beam-cta__edge" aria-hidden="true"></span><span class="beam-cta__face">{label}</span></a>')

def depos(p):
    # depoimentos de um projeto: a chave depo aceita uma tupla (texto, quem, contexto) ou uma lista delas
    d = p.get('depo')
    return [] if not d else d if isinstance(d, list) else [d]

NAV = [('projetos', 'Projetos'), ('servicos', 'Serviços'), ('processo', 'Como trabalho'), ('perguntas', 'Perguntas')]

def head(title, desc, path='', og='assets/og-image.png'):
    path = path.removesuffix('.html')   # a Cloudflare serve /case-x e redireciona /case-x.html para lá: a URL oficial vai sem .html
    return f'''<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="theme-color" content="#000000">
<link rel="icon" href="assets/favicon/favicon.ico" sizes="any">
<link rel="icon" type="image/png" sizes="32x32" href="assets/favicon/favicon-32.png">
<link rel="apple-touch-icon" href="assets/favicon/apple-touch-icon.png">
<meta property="og:type" content="website">
<meta property="og:locale" content="pt_BR">
<meta property="og:site_name" content="Lucas Sousa">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{SITE_URL}/{path}">
<link rel="canonical" href="{SITE_URL}/{path}">
<link rel="alternate" hreflang="pt-BR" href="{SITE_URL}/{path}">
<link rel="alternate" hreflang="en" href="{SITE_URL}/en/{path}">
<link rel="alternate" hreflang="es" href="{SITE_URL}/es/{path}">
<link rel="alternate" hreflang="x-default" href="{SITE_URL}/{path}">
<meta property="og:image" content="{SITE_URL}/{og}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter+Tight:wght@300;400;500;600&display=swap">
<link rel="stylesheet" href="css/site.css">
<script>document.documentElement.classList.add('js')</script>
'''

LANGS = [('pt', 'PT', 'pt-BR', 'Português'), ('en', 'EN', 'en', 'English'), ('es', 'ES', 'es', 'Español')]

def lang_switch(cur, page):
    # links para a mesma página nos outros idiomas (PT na raiz, EN e ES em /en/ e /es/)
    out = []
    for code, lab, hl, name in LANGS:
        if code == cur: href = page
        elif cur == 'pt': href = f'{code}/{page}'
        else: href = f'../{page}' if code == 'pt' else f'../{code}/{page}'
        cur_attr = ' aria-current="true"' if code == cur else ''
        out.append(f'<a href="{href}" hreflang="{hl}" lang="{hl}" title="{name}"{cur_attr}>{lab}</a>')
    return '<div class="lang" role="group" aria-label="Idioma">' + ''.join(out) + '</div>'

def masthead(home, page='index.html'):
    pre = '' if home else 'index.html'
    links = '\n'.join(f'          <a href="{pre}#{i}">{t}</a>' for i, t in NAV)
    dlinks = ''.join(f'<a href="{pre}#{i}">{t}</a>' for i, t in NAV)
    return f'''<a class="skip" href="#main">Pular para o conteúdo</a>

<header class="masthead" id="masthead">
  <div class="shell">
    <div class="mast" id="mast">
      <svg class="mast__edge" aria-hidden="true" focusable="false"><defs><linearGradient id="mastLit" gradientUnits="userSpaceOnUse" x1="0" y1="0" x2="100" y2="0"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset=".5" stop-color="#fff" stop-opacity=".5"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient></defs><path class="mast__edge-line"/><path class="mast__edge-lit"/></svg>
      <div class="mast__card">
        <a class="mast__tab" href="{'#top' if home else 'index.html'}" aria-label="Lucas Sousa, {'voltar ao topo' if home else 'página inicial'}">{MARK}<span class="wordmark">Lucas Sousa</span></a>
        <nav class="navlinks" aria-label="Principal">
{links}
          <a class="nav-cta" href="#contato" data-wa="{MSG_DIAG}">Diagnóstico gratuito</a>
        </nav>
        {lang_switch('pt', page)}
        <button class="menu-btn" id="menuBtn" type="button" aria-expanded="false" aria-controls="drawer">Menu</button>
      </div>
    </div>
  </div>
</header>
<div class="drawer" id="drawer" aria-label="Menu" role="dialog" aria-modal="true" aria-hidden="true">
  <nav aria-label="Menu">{dlinks}</nav>
  <div class="drawer__foot"><a class="btn btn--solid" href="#contato" data-wa="{MSG_DIAG}">Agendar diagnóstico gratuito</a><p class="small">Abre uma conversa no WhatsApp. Resposta em até 1 dia útil.</p></div>
</div>
'''

def footer(home):
    pre = '' if home else 'index.html'
    nav = ''.join(f'<a href="{pre}#{i}">{t}</a>' for i, t in NAV)
    return f'''<footer class="foot" id="contato">
  <div class="shell">
    <div class="foot__shape">
      <svg class="foot__edge" aria-hidden="true" focusable="false"></svg>
      <div class="foot__card">
        <p class="foot__tab">{MARK}<span class="wordmark">Lucas Sousa</span></p>
        <div class="foot__top">
          <div class="foot__say">
            <h2 class="foot__stmt">Tem um projeto em mente?</h2>
            <p class="foot__lede">Me conta o que você precisa. Em 30 minutos você sai com um plano.</p>
            <div class="foot__acts">
              <a class="btn btn--solid btn--roll" href="#contato" data-wa="{MSG_DIAG}"><span class="btn__roll"><span>Agendar diagnóstico gratuito</span><span aria-hidden="true">Agendar diagnóstico gratuito</span></span></a>
              <a class="btn btn--ghost" href="#contato" data-wa="{MSG_CONTATO}">Só mandar uma mensagem</a>
            </div>
          </div>
          <div class="foot__cols">
            <nav class="foot__col" aria-labelledby="foot-c1"><p class="foot__colh" id="foot-c1">Navegação</p>{nav}</nav>
            <nav class="foot__col" aria-labelledby="foot-c2"><p class="foot__colh" id="foot-c2">Contato</p><a href="#contato" data-wa="{MSG_CONTATO}">WhatsApp</a><a href="mailto:{EMAIL}">{EMAIL}</a><a href="{LINKEDIN}" target="_blank" rel="noopener me">LinkedIn</a><a href="{GITHUB}" target="_blank" rel="noopener me">GitHub</a></nav>
          </div>
        </div>
        <div class="foot__bar">
          <p class="foot__fine">© <span id="year">2026</span> Lucas Sousa · Engenheiro de Software · Atendo todo o Brasil.</p>
          <a class="foot__law" href="{'#top' if home else 'index.html'}">{'Voltar ao topo' if home else 'Página inicial'}</a>
        </div>
      </div>
    </div>
  </div>
</footer>
'''

SCRIPTS = '<script src="js/site.js" defer></script>\n<script src="js/chrome-cta.js" defer></script>\n'

def mark(cmd): return f'<div class="mark mark--cmd"><span><b>$</b>{cmd}</span></div>'

def proj_card(p, hero=False, flip=False):
    cls = 'proj proj--hero' + (' proj--flip' if flip else '') + ' rv' if hero else 'proj rv'
    return f'''      <article class="{cls}">
        <a class="proj__img" href="case-{p['slug']}.html" tabindex="-1" aria-hidden="true"><img src="assets/projetos/{p['slug']}-capa.webp" width="1600" height="1000" alt="" loading="lazy" decoding="async"><span class="proj__n">{p['n']}</span></a>
        <div class="proj__body">
          <p class="proj__meta"><span>{p['tipo']}</span><span>{p.get('selo', 'No ar')}</span></p>
          <h3 class="proj__t">{p['nome']}</h3>
          <p class="proj__r">{p['res']}</p>
          <a class="tlink proj__go" href="case-{p['slug']}.html">Ver o case<span class="visually-hidden">: {p['nome']}</span> →</a>
        </div>
      </article>'''

def faq_deck():
    out = []
    for i, (tab, q, ans) in enumerate(FAQ):
        nxt = FAQ[(i + 1) % len(FAQ)][1]
        ps = ''.join(f'<p>{a}</p>' for a in ans)
        grad = ('<defs><linearGradient id="fqLit" gradientUnits="userSpaceOnUse" x1="0" y1="0" x2="100" y2="0"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset=".5" stop-color="#fff" stop-opacity=".55"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient></defs>' if i == 0 else '')
        out.append(f'''        <article class="fq{' is-front' if i == 0 else ''}" style="--d:{i}">
          <svg class="fq__edge" aria-hidden="true" focusable="false">{grad}<path class="fq__line"/><path class="fq__lit"/></svg>
          <div class="fq__card">
            <button class="fq__tab" type="button" aria-expanded="{'true' if i == 0 else 'false'}" aria-controls="fqa{i+1}"><span>{tab}</span><i aria-hidden="true"></i></button>
            <div class="fq__body">
              <h3 class="fq__q">{q}</h3>
              <div class="fq__a" id="fqa{i+1}"{'' if i == 0 else ' inert'}><div>{ps}<button class="fq__next" type="button">A seguir <b>{nxt}</b></button></div></div>
            </div>
          </div>
        </article>''')
    return '\n'.join(out)

def tech_icon(slug):
    s = (Path(__file__).parent / 'icons' / f'{slug}.svg').read_text(encoding='utf-8')
    d = re.search(r'<path d="([^"]+)"', s).group(1)
    return f'<svg viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path d="{d}"/></svg>'

def hive_html():
    tiles = [f'<li class="hex" style="--q:{q};--r:{r}" data-d="{d}"><span class="hex__in">{tech_icon(ic)}<span>{nm}</span></span></li>'
             for nm, ic, q, r, d in STACK]
    tiles += [f'<li class="hex hex--blank{c}" style="--q:{q};--r:{r}" data-d="{d}" aria-hidden="true"></li>' for q, r, d, c in STACK_BLANK]
    return f'''<div class="hive" id="hive">
      <div class="hive__stage">
        <div class="hive__fog" aria-hidden="true"><i></i><i></i><i></i><i></i></div>
        <div class="hive__sun" aria-hidden="true"><i class="hive__corona"></i></div>
        <div class="hive__big" aria-hidden="true">4</div>
        <p class="hive__cap"><b>4 camadas, um responsável.</b><br>Interface, servidor, IA e automação.</p>
        <ul class="hive__comb" aria-label="Tecnologias que eu uso">
          {''.join(tiles)}
        </ul>
      </div>
      <p class="hive__hint"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false"><path d="M9 11V5.5a1.5 1.5 0 0 1 3 0V10m0-1.5a1.5 1.5 0 0 1 3 0V11m0-1a1.5 1.5 0 0 1 3 0v4.5a6 6 0 0 1-6 6h-1.2a5 5 0 0 1-3.9-1.9L4.6 15a1.6 1.6 0 0 1 2.3-2.2L9 14.5"/></svg><span class="hint-hover">Passe o mouse num hexágono para empurrar, ou pegue um e arraste para fora da colmeia.</span><span class="hint-touch">Toque num hexágono para balançar.</span></p>
    </div>'''

def hub_html():
    def card(ico, t, d):
        return (f'<li><div class="hub__card"><span class="hub__ico"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.4" '
                f'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false">{HUB_ICO[ico]}</svg></span>'
                f'<span><span class="hub__t">{t}</span><span class="hub__d">{d}</span></span><i class="hub__port" aria-hidden="true"></i></div></li>')
    return f'''<div class="hub" id="hub">
      <svg class="hub__wires" id="hubWires" aria-hidden="true" xmlns="http://www.w3.org/2000/svg"></svg>
      <ul class="hub__col hub__col--l" aria-label="Onde o cliente chega">{''.join(card(*c) for c in HUB_L)}</ul>
      <div class="hub__core">
        <i class="hub__stem hub__stem--t" aria-hidden="true"></i>
        <div class="orb" role="img" aria-label="Lucas Sousa no centro, ligando os canais de atendimento aos sistemas">
          <i class="orb__ring" aria-hidden="true"></i>
          <div class="orb__u">{MARK}</div>
          <i class="orb__hit" aria-hidden="true"></i><i class="orb__flare" aria-hidden="true"></i><i class="orb__foot" aria-hidden="true"></i>
        </div>
        <i class="hub__stem hub__stem--b" aria-hidden="true"></i>
        <p class="hub__cap"><b>Um fluxo só.</b>Do primeiro contato ao registro.</p>
      </div>
      <ul class="hub__col hub__col--r" aria-label="Onde vira trabalho">{''.join(card(*c) for c in HUB_R)}</ul>
    </div>'''

JSONLD = '''<script type="application/ld+json">
{"@context":"https://schema.org","@type":"Person","name":"Lucas Sousa","jobTitle":"Engenheiro de Software",
 "description":"Sites, sistemas sob medida, apps e automações para empresas, startups e agências.",
 "url":"''' + SITE_URL + '''/","sameAs":["''' + LINKEDIN + '''","''' + GITHUB + '''"],"knowsAbout":["Desenvolvimento web","Sistemas sob medida","Automação","Apps mobile","React","TypeScript","Supabase","PostgreSQL","AWS","n8n","IA aplicada"]}
</script>
'''

# ------------------------------------------------------------------ index.html
def index():
    p0, rest = PROJETOS[0], PROJETOS[1:]
    servs = [
        ('01', 'Sites e landing pages', 'Rápidos, bonitos no celular e prontos para aparecer no Google. Para quem precisa vender ou ser encontrado.', 'Ver projetos de sites'),
        ('02', 'Sistemas sob medida', 'Painéis, áreas de cliente, agendamentos, controle de pedidos. Para quem já cresceu além da planilha.', 'Ver projetos de sistemas'),
        ('03', 'Automações e integrações', 'WhatsApp, e-mail, planilhas, CRM e APIs conversando sozinhos. Para quem perde horas em tarefa repetida.', 'Ver automações'),
        ('04', 'Apps mobile', 'Android e iOS a partir do mesmo código. Para quem precisa estar no bolso do cliente.', 'Ver projetos de apps'),
    ]
    steps = [
        ('Diagnóstico', 'Uma chamada de 30 minutos para entender o problema. Você recebe um plano com escopo, prazo e valor por escrito.'),
        ('Protótipo', 'Antes de programar, você vê e aprova as telas. Mudar aqui é barato.'),
        ('Entregas semanais', 'Toda semana tem algo novo funcionando para você testar. Sem caixa-preta e sem surpresa no fim.'),
        ('Lançamento e suporte', 'Coloco no ar, acompanho os primeiros dias e fico disponível para ajustes pelo período combinado no plano.'),
    ]
    # só depoimentos reais, enviados pelo usuário (chave depo de cada projeto): (texto, quem, contexto)
    quotes = [q for p in PROJETOS for q in depos(p)]
    marq = ''.join(f'{t} <span>{s}</span> ' for t, s in [('Sites', 'Sistemas sob medida'), ('Automações', 'Apps mobile'), ('Integrações', 'Landing pages'), ('Painéis', 'Áreas de cliente')])
    html = head('Lucas Sousa · Engenheiro de Software | Sites, sistemas e apps',
                'Sites, sistemas sob medida, apps e automações para empresas, startups e agências. Fale direto com quem escreve o código. Diagnóstico gratuito de 30 minutos.') + JSONLD + '</head>\n<body>\n' + masthead(True) + f'''
<main id="main">

<!-- ============================== HERO ============================== -->
<section class="hero" id="top" aria-labelledby="hero-h">
  <div class="hero__bg" aria-hidden="true"></div>
  <div class="hero__plot" aria-hidden="true"></div>
  <div class="hero__brand" id="heroBrand" aria-hidden="true"><span class="hero__brand-ghost">ls<i class="hb-c"></i></span><span class="hero__brand-lit">ls<i class="hb-c"></i></span></div>
  <div class="beams" aria-hidden="true">
    <b style="--x:8%;--r:-9deg"><i style="--dl:.4s;--t:8s"></i></b>
    <b style="--x:17%;--r:-7deg"><i style="--dl:2.6s;--t:7s"></i></b>
    <b style="--x:26%;--r:-5deg"><i style="--dl:5.1s;--t:9s"></i></b>
    <b style="--x:35%;--r:-3deg"><i style="--c:#C9A227;--dl:1.2s;--t:7.5s"></i></b>
    <b style="--x:53%;--r:1deg"><i style="--dl:3.8s;--t:8.5s"></i></b>
    <b style="--x:71%;--r:5deg"><i style="--c:#C9A227;--dl:4.6s;--t:7s"></i></b>
    <b style="--x:89%;--r:9deg"><i style="--dl:.9s;--t:9s"></i></b>
  </div>
  <div class="hero__lamp" aria-hidden="true"></div>
  <div class="shell">
    <div class="hero__copy">
      <div class="mark fade-in"><span><b>ls</b>Engenheiro de Software · Atendo todo o Brasil</span></div>
      <h1 class="d1 hero__h" id="hero-h"><span class="ln"><span class="ln-i">Eu construo o software</span></span><span class="ln"><span class="ln-i">e coloco no <span class="nw">ar.<i class="caret" aria-hidden="true"></i></span></span></span></h1>
      <p class="lede fade-in">Sites, sistemas sob medida, apps e automações para empresas, startups e agências. Você fala direto com quem escreve o código, do primeiro rascunho ao deploy.</p>
      <div class="hero__acts fade-in">
        {chrome('Agendar diagnóstico gratuito', MSG_DIAG)}
        {beam('Ver projetos', '#projetos')}
      </div>
      <p class="small hero__fine fade-in">30 minutos por vídeo. Você sai com um plano, uma estimativa e o próximo passo claro.</p>
      <p class="trust fade-in"><span><b>30+</b> projetos entregues</span><span><b>6</b> anos de experiência</span><span>React · TypeScript · Supabase</span></p>
    </div>
  </div>
</section>

<div class="marq" aria-hidden="true"><div class="marq__track">{marq}</div></div>

<!-- ============================== PROJETOS ============================== -->
<section class="band" id="projetos" aria-labelledby="h-proj">
  <div class="shell">
    <header class="sect-head rv">
      {mark('ls ~/projetos')}
      <h2 class="d2" id="h-proj">Projetos no <span class="nw">ar.<i class="caret" aria-hidden="true"></i></span></h2>
      <p class="lede">Cada um começou com um problema de negócio. Aqui está o que eu construí e o que mudou.</p>
    </header>
    <div class="projs{' projs--duo' if len(rest) == 2 else ''}">
{proj_card(p0, True)}
{chr(10).join(proj_card(p, len(rest) == 1, True) for p in rest)}
    </div>
  </div>
</section>

<!-- ============================== SERVIÇOS ============================== -->
<section class="band" id="servicos" aria-labelledby="h-serv">
  <div class="shell">
    <header class="sect-head rv">
      {mark('cat servicos.md')}
      <h2 class="d2" id="h-serv">O que eu posso construir para você.</h2>
    </header>
    <div class="servs">
{chr(10).join(f"""      <article class="panel serv rv"><span class="serv__n">{n}</span><h3 class="serv__t">{t}</h3><p class="serv__d">{d}</p><a class="tlink" href="{'#integracoes' if n == '03' else '#projetos'}">{l} →</a></article>""" for n, t, d, l in servs)}
    </div>
    <p class="aside-line rv">Tem uma startup e precisa de um MVP? É uma agência e quer um dev parceiro para entregar com a sua marca? <a class="tlink" href="#contato" data-wa="{MSG_STARTUP}">Vamos conversar →</a></p>
  </div>
</section>

<!-- ============================== INTEGRAÇÕES (hub) ============================== -->
<section class="band" id="integracoes" aria-labelledby="h-int">
  <div class="shell">
    <header class="sect-head rv">
      {mark('./integrar --tudo')}
      <h2 class="d2" id="h-int">Seu negócio, tudo conversando.</h2>
      <p class="lede">A mensagem que chega no WhatsApp vira registro no sistema, aviso para a equipe e resposta para o cliente. Sem ninguém copiando e colando.</p>
    </header>
  </div>
  <div class="shell shell--wide">
    {hub_html()}
  </div>
</section>

<!-- ============================== STACK (colmeia) ============================== -->
<section class="band" id="stack" aria-labelledby="h-stack">
  <div class="shell">
    <header class="sect-head rv">
      {mark('cat package.json')}
      <h2 class="d2" id="h-stack">Com o que eu construo.</h2>
      <p class="lede">Front-end, back-end, IA e automação no mesmo projeto, sem terceirizar pedaço. A IA entra onde ajuda. Onde o número precisa estar certo, quem decide é o código.</p>
    </header>
    {hive_html()}
  </div>
</section>

<!-- ============================== PROCESSO (livro 3D: js/book.js) ============================== -->
<section class="band proc-book" id="processo" aria-labelledby="h-proc">
  <div class="pin-frame" id="pinFrame">
    <div id="stage" aria-hidden="true"><canvas id="gl"></canvas></div>
    <div class="pin-inner">
      <div class="pin-head">
        <div class="mark mark--cmd"><span><b>$</b>man processo</span></div>
        <h2 class="d2" id="h-proc">Do caderno ao ar.</h2>
      </div>
      <div class="pin-rig" aria-hidden="true"><div class="brackets"><i></i><i></i><i></i><i></i></div></div>
      <div class="pin-rail" aria-hidden="true"><span class="pin-rail__line"><i id="pinRailFill"></i></span><ol class="pin-steps" id="pinSteps">
{chr(10).join(f"""        <li class="pin-step{' is-on' if i == 0 else ''}"><b>0{i+1}</b><span>{r}</span></li>""" for i, r in enumerate(['Diagnóstico', 'Protótipo', 'Entregas semanais', 'No ar']))}
      </ol></div>
      <div class="plate" id="plate" aria-hidden="true">
{chr(10).join(f"""        <div class="pv"><img src="assets/projetos/{f}.webp" srcset="assets/projetos/{f}-800.webp 800w, assets/projetos/{f}.webp 1600w" sizes="(min-width: 861px) 340px, 82vw" width="1600" height="1000" alt="" loading="lazy" decoding="async"></div>""" for f in BOOK_SHOTS)}
      </div>
      <ol class="beats" id="beats">
{chr(10).join(f"""        <li class="beat" data-beat="{i}"><span class="beat__n">0{i+1}</span><h3>{t}</h3><p>{d}</p></li>""" for i, (t, d) in enumerate(steps))}
      </ol>
    </div>
  </div>
  <div class="shell proc-after">
    <ul class="tier__list">
      <li>O código é seu, no seu repositório, documentado.</li>
      <li>Você fala comigo, sem intermediário.</li>
      <li>Prazo e valor fechados antes de começar.</li>
    </ul>
  </div>
</section>

<!-- ============================== DIAGNÓSTICO ============================== -->
<section class="band" id="diagnostico" aria-labelledby="h-diag">
  <div class="shell">
    <div class="panel glow diag rv">
      <div class="diag__copy">
        {mark('./diagnostico --gratuito')}
        <h2 class="d2" id="h-diag">Comece com 30 minutos e um plano na mão.</h2>
        <p class="body-lg">Me conte o que você precisa. Em meia hora, a gente transforma a ideia num plano concreto, com escopo, prazo e caminho técnico.</p>
        {chrome('Agendar meu diagnóstico', MSG_DIAG)}
        <p class="diag__fine">Abre uma conversa no WhatsApp. Você manda uma linha sobre o projeto e a gente marca o horário.</p>
      </div>
      <div class="tier">
        <div class="tier__price"><div class="tier__q"><span class="tier__n">O que você leva da chamada</span></div></div>
        <p class="tier__p">R$ 0<small>30 min, por vídeo</small></p>
        <ul class="tier__list">
          <li><b>O que construir primeiro</b>e o que pode esperar.</li>
          <li><b>O caminho técnico</b>que tipo de solução faz sentido e o que dá para usar pronto.</li>
          <li><b>Uma faixa de prazo e investimento</b>para decidir com números.</li>
          <li><b>Tudo por escrito</b>em até 2 dias úteis.</li>
        </ul>
      </div>
    </div>
  </div>
</section>

<!-- ============================== DEPOIMENTOS ============================== -->
<section class="band" id="depoimentos" aria-labelledby="h-dep">
  <div class="shell">
    <header class="sect-head rv">
      {mark('cat depoimentos.txt')}
      <h2 class="d2" id="h-dep">O que disseram sobre o trabalho.</h2>
    </header>
  </div>
  <!-- carrossel contínuo: a 2ª cópia (aria-hidden) fecha o laço; pausa ao passar o mouse, ao focar ou no botão -->
  <div class="qmq rv" style="--qmq-dur:{len(quotes) * 15}s">
    <div class="qmq__track">
{chr(10).join(f"""      <ul class="qmq__set"{' aria-hidden="true"' if k else ''}>
{chr(10).join(f'''        <li><figure class="quote{' quote--short' if len(re.sub('<[^>]+>', '', q)) < 110 else ''}"><blockquote>{q}</blockquote><figcaption><span><b>{who}</b>{ctx}</span></figcaption></figure></li>''' for q, who, ctx in quotes)}
      </ul>""" for k in range(2))}
    </div>
  </div>
  <div class="shell qmq__ctl">
    <button class="qmq__btn" type="button" aria-pressed="false" aria-label="Pausar depoimentos"><svg class="i-pause" viewBox="0 0 24 24" aria-hidden="true"><path d="M8 5v14M16 5v14"/></svg><svg class="i-play" viewBox="0 0 24 24" aria-hidden="true"><path d="M8 5.5v13l10.5-6.5z"/></svg></button>
  </div>
  <script>(()=>{{const b=document.querySelector('.qmq__btn'),m=document.querySelector('.qmq');b&&m&&b.addEventListener('click',()=>{{const p=b.getAttribute('aria-pressed')!=='true';b.setAttribute('aria-pressed',p);m.classList.toggle('is-paused',p)}})}})()</script>
</section>

<!-- ============================== PERGUNTAS ============================== -->
<section class="band" id="perguntas" aria-labelledby="h-faq">
  <div class="shell">
    <header class="sect-head rv">
      {mark('help')}
      <h2 class="d2" id="h-faq">Perguntas frequentes.</h2>
    </header>
    <div class="fq-deck" id="fqDeck">
{faq_deck()}
    </div>
  </div>
</section>

</main>

''' + footer(True) + SCRIPTS + '<script src="js/book.js" defer></script>\n</body>\n</html>\n'
    return html

# ------------------------------------------------------------------ case-<slug>.html
def host(url): return url.split('//', 1)[-1].rstrip('/')

def img_wh(name):
    from PIL import Image                     # largura e altura reais, para o navegador reservar o espaço
    with Image.open(ROOT / 'assets' / 'projetos' / f'{name}.webp') as im: return f'width="{im.width}" height="{im.height}"'

def case(i):
    p = PROJETOS[i]; nx = PROJETOS[(i + 1) % len(PROJETOS)]
    msg = f'Olá, Lucas! Vi o case {p["nome"]} no seu portfólio e quero algo parecido para o meu negócio.'
    ext = '<span class="visually-hidden"> (abre em nova aba)</span>'
    itens = ''.join(f'<li><b>{t}</b>{d}</li>' for t, d in p['itens'])
    decs = ''.join(f'<li><b>{t}</b>{d}</li>' for t, d in p['decs'])
    stats = ''.join(f'<div class="stat"><span class="stat__v">{v}</span><span class="stat__l">{l}</span></div>' for v, l in p['stats'])
    gal = ''.join(f'<figure class="shot rv"><img src="assets/projetos/{p["slug"]}-{k}.webp" {img_wh(p["slug"] + "-" + k)} alt="{c}" loading="lazy" decoding="async"><figcaption>{c}</figcaption></figure>' for k, c in p['gal'])
    paras = lambda xs: ''.join(f'<p>{x}</p>' for x in xs)
    return head(f'{p["seo_t"]} · Lucas Sousa', p['desc'], f'case-{p["slug"]}.html', f'assets/og/{p["slug"]}.jpg') + '</head>\n<body>\n' + masthead(False, f'case-{p["slug"]}.html') + f'''
<main id="main">
<article>
  <header class="case-hero">
    <div class="shell">
      <nav class="crumbs" aria-label="Você está em"><a href="index.html#projetos">Projetos</a><span>/</span>{p['nome']}</nav>
      <h1 class="d2">{p['nome']}</h1>
      <p class="lede">{p['lede']}</p>
      <dl class="meta">
        <div><dt>{p.get('cliente_rot', 'Cliente')}</dt><dd>{p['cliente']}</dd></div>
        <div><dt>Tipo</dt><dd>{p['tipo']}</dd></div>
        <div><dt>Stack</dt><dd>{p['stack']}</dd></div>
        <div><dt>{p.get('url_rot', 'No ar')}</dt><dd><a class="tlink" href="{p['url']}" target="_blank" rel="noopener">{p.get('url_txt') or host(p['url'])} ↗{ext}</a></dd></div>
      </dl>
    </div>
  </header>

  <div class="shell">
    <div class="proj__img case-cover rv"><img src="assets/projetos/{p['slug']}-capa.webp" width="1600" height="1000" alt="{p['alt']}" fetchpriority="high"></div>

    <section class="case-sec rv"><h2><span>01</span>O desafio</h2><div class="case-sec__b">{paras(p['desafio'])}</div></section>
    <section class="case-sec rv"><h2><span>02</span>{p.get('feito_t', 'O que eu construí')}</h2><div class="case-sec__b">{paras(p['feito'])}<ul class="decs">{itens}</ul></div></section>
    <section class="case-sec rv"><h2><span>03</span>Decisões técnicas</h2><div class="case-sec__b"><ul class="decs">{decs}</ul></div></section>
    <section class="case-sec rv"><h2><span>04</span>Em números</h2><div class="case-sec__b"><div class="stats">{stats}</div></div></section>
    <section class="case-sec case-sec--gal" aria-labelledby="h-telas"><h2 id="h-telas" class="rv"><span>05</span>Telas</h2><div class="shots">{gal}</div></section>
{f'''    <section class="case-sec rv"><h2><span>06</span>{'Depoimentos' if len(depos(p)) > 1 else 'Depoimento'}</h2><div class="case-sec__b">{''.join(f'<figure class="quote case-quote"><blockquote>{q}</blockquote><figcaption><span><b>{who}</b>{ctx}</span></figcaption></figure>' for q, who, ctx in depos(p))}</div></section>
''' if depos(p) else ''}
    <div class="panel glow case-cta rv">
      {mark('./diagnostico --gratuito')}
      <h2 class="d2">Quer algo parecido para o seu negócio?</h2>
      <p class="lede">Em 30 minutos você sai com um plano, um caminho técnico e uma estimativa.</p>
      <div class="hero__acts">{chrome('Quero algo parecido', msg)}{beam(p.get('cta_txt', 'Ver o site no ar'), p['url'])}</div>
    </div>

    <a class="next" href="case-{nx['slug']}.html"><span>Próximo projeto</span><span class="next__t">{nx['nome']} →</span></a>
  </div>
</article>
</main>

''' + footer(False) + SCRIPTS + '</body>\n</html>\n'

# ------------------------------------------------------------------ idiomas
MISSING = {}
ATTR_RE = re.compile(r'\b(alt|aria-label|title|placeholder|data-wa|content)="([^"]*)"')

def _tr(t, lang, where):
    k = t.strip()
    if not k or not re.search(r'[A-Za-zÀ-ú]', k) or k in SAME: return t
    if k in TR:
        v = TR[k][0 if lang == 'en' else 1]
        return t[:len(t) - len(t.lstrip())] + v + t[len(t.rstrip()):]
    MISSING.setdefault(k, where)
    return t

def localize(html, lang, page):
    loc = {'en': ('en', 'en_US'), 'es': ('es', 'es_ES')}[lang]
    html = html.replace('<html lang="pt-BR">', f'<html lang="{loc[0]}">', 1)
    html = html.replace('<meta property="og:locale" content="pt_BR">', f'<meta property="og:locale" content="{loc[1]}">', 1)
    # URLs próprias desta versão (canonical, og:url e JSON-LD); as alternates continuam apontando para cada idioma
    html = re.sub(r'(<meta property="og:url" content="|<link rel="canonical" href=")' + re.escape(SITE_URL) + '/', r'\g<1>' + SITE_URL + f'/{lang}/', html)
    html = re.sub(r'<div class="lang"[^>]*>.*?</div>', lang_switch(lang, page), html, count=1, flags=re.S)
    parts = re.split(r'(<script\b.*?</script>|<style\b.*?</style>)', html, flags=re.S)
    for k, part in enumerate(parts):
        if k % 2:
            if 'application/ld+json' in part:
                part = part.replace(f'"url":"{SITE_URL}/"', f'"url":"{SITE_URL}/{lang}/"')
                part = re.sub(r'"([^"]+)"', lambda m: '"' + (TR[m[1]][0 if lang == 'en' else 1] if m[1] in TR else m[1]) + '"', part)
            parts[k] = part
            continue
        part = re.sub(r'>([^<]+)<', lambda m: '>' + _tr(m[1], lang, page) + '<', part)
        part = ATTR_RE.sub(lambda m: f'{m[1]}="{_tr(m[2], lang, page)}"' if not m[2].startswith(('http', 'width=', '#')) else m[0], part)
        parts[k] = part
    html = ''.join(parts)
    html = re.sub(r'\b(src|href)="((?:assets|css|js)/)', r'\1="../\2', html)
    html = html.replace('src="../js/book.js"', f'src="../js/book-{lang}.js"')
    return html

def book_js(lang):
    js = (Path(__file__).parent / 'comp-book.js').read_text(encoding='utf-8')
    if lang == 'pt': return js
    for pt, en, es in BOOK:
        assert pt in js, pt
        js = js.replace(pt, en if lang == 'en' else es)
    return js

# ------------------------------------------------------------------ Google: robots, sitemap, 404 e prévias
PAGE_404 = """<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Página não encontrada · Lucas Sousa</title>
<meta name="robots" content="noindex">
<link rel="icon" href="/assets/favicon/favicon.ico" sizes="any">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter+Tight:wght@400;500;600&display=swap">
<style>
*{box-sizing:border-box;margin:0}
body{min-height:100vh;display:grid;place-items:center;padding:32px;background:#000;color:#fff;font-family:"Inter Tight",system-ui,sans-serif;text-align:center}
main{max-width:560px}
.code{font:500 13px/1 ui-monospace,Menlo,Consolas,monospace;color:#C9A227;letter-spacing:.04em}
h1{text-wrap:balance;font-size:clamp(34px,6vw,56px);font-weight:600;letter-spacing:-.035em;line-height:1.02;margin:18px 0 14px}
h1 i{display:inline-block;width:.42em;height:.74em;margin-left:.08em;background:#C9A227;vertical-align:-.04em}
p{color:#9A9AA3;font-size:17px;line-height:1.5}
p+p{margin-top:6px;font-size:15px}
nav{display:flex;flex-wrap:wrap;justify-content:center;gap:10px;margin-top:30px}
a{color:#fff;text-decoration:none;border:1px solid rgba(255,255,255,.16);border-radius:999px;padding:12px 20px;font-size:15px;font-weight:500;transition:border-color .2s}
a:hover,a:focus-visible{border-color:rgba(201,162,39,.6)}
</style>
</head>
<body>
<main>
  <div class="code">$ ls: 404</div>
  <h1>Página não <span style="white-space:nowrap">encontrada<i aria-hidden="true"></i></span></h1>
  <p>O endereço pode ter mudado ou foi digitado errado.</p>
  <p class="alt" lang="en">Page not found. <span lang="es">Página no encontrada.</span></p>
  <nav aria-label="Voltar ao site">
    <a href="/">Ir para o início</a>
    <a href="/en/" lang="en" hreflang="en">English</a>
    <a href="/es/" lang="es" hreflang="es">Español</a>
  </nav>
</main>
<script>
(() => {
  // idioma: pela pasta do endereço (/en/, /es/) ou, fora delas, pelo idioma do navegador
  const T = {
    pt: ['Página não encontrada', 'O endereço pode ter mudado ou foi digitado errado.', 'Ir para o início', 'Voltar ao site'],
    en: ['Page not found', 'The address may have changed or been mistyped.', 'Go to the home page', 'Back to the site'],
    es: ['Página no encontrada', 'La dirección puede haber cambiado o estar mal escrita.', 'Ir al inicio', 'Volver al sitio'],
  };
  const NAME = { pt: 'Português', en: 'English', es: 'Español' }, HL = { pt: 'pt-BR', en: 'en', es: 'es' };
  const p = location.pathname, nav = (navigator.language || '').slice(0, 2);
  const lang = /\\/en(\\/|$)/.test(p) ? 'en' : /\\/es(\\/|$)/.test(p) ? 'es' : T[nav] ? nav : 'pt';
  // aberto direto do disco (file://), "/" seria a raiz do computador: usa caminhos relativos a esta página
  const local = location.protocol === 'file:';
  const href = l => local ? (l === 'pt' ? '' : l + '/') + 'index.html' : (l === 'pt' ? '/' : '/' + l + '/');
  const [h, msg, home, label] = T[lang], words = h.split(' '), last = words.pop();
  document.documentElement.lang = HL[lang];
  document.title = h + ' · Lucas Sousa';
  document.querySelector('h1').innerHTML = words.join(' ') + ' <span style="white-space:nowrap">' + last + '<i aria-hidden="true"></i></span>';
  document.querySelector('main p').textContent = msg;
  if (lang !== 'pt') document.querySelector('.alt').remove();
  const n = document.querySelector('nav');
  n.setAttribute('aria-label', label);
  n.innerHTML = '<a href="' + href(lang) + '">' + home + '</a>' + Object.keys(T).filter(l => l !== lang)
    .map(l => '<a href="' + href(l) + '" lang="' + HL[l] + '" hreflang="' + HL[l] + '">' + NAME[l] + '</a>').join('');
})();
</script>
</body>
</html>
"""

def seo_files(names):
    import datetime
    from PIL import Image
    hoje = datetime.date.today().isoformat()
    # robots.txt: tudo liberado, aponta para o sitemap
    (ROOT / 'robots.txt').write_text(f'User-agent: *\nAllow: /\n\nSitemap: {SITE_URL}/sitemap.xml\n', encoding='utf-8')
    # sitemap.xml com as 3 versões de cada página ligadas por hreflang
    def loc(lang, name):
        pre = '' if lang == 'pt' else lang + '/'
        return f'{SITE_URL}/{pre}{"" if name == "index.html" else name.removesuffix(".html")}'
    urls = []
    for name in names:
        alts = ''.join(f'\n    <xhtml:link rel="alternate" hreflang="{hl}" href="{loc(l, name)}"/>' for l, hl in (('pt', 'pt-BR'), ('en', 'en'), ('es', 'es')))
        alts += f'\n    <xhtml:link rel="alternate" hreflang="x-default" href="{loc("pt", name)}"/>'
        pri = '1.0' if name == 'index.html' else '0.8'
        for l in ('pt', 'en', 'es'):
            urls.append(f'  <url>\n    <loc>{loc(l, name)}</loc>\n    <lastmod>{hoje}</lastmod>\n    <priority>{pri}</priority>{alts}\n  </url>')
    (ROOT / 'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n' + '\n'.join(urls) + '\n</urlset>\n', encoding='utf-8')
    (ROOT / '404.html').write_text(PAGE_404, encoding='utf-8')
    # prévia de cada case (WhatsApp, LinkedIn): a capa do projeto em 1200x630 JPG
    og = ROOT / 'assets' / 'og'; og.mkdir(exist_ok=True)
    for p in PROJETOS:
        im = Image.open(ROOT / 'assets' / 'projetos' / f'{p["slug"]}-capa.webp').convert('RGB')
        im = im.resize((1200, round(im.height * 1200 / im.width)), Image.LANCZOS)
        top = 0 if p['slug'] != 'ferry-boat' else max(0, (im.height - 630) // 3)
        im.crop((0, top, 1200, top + 630)).save(og / f'{p["slug"]}.jpg', quality=84, optimize=True, progressive=True)

# ------------------------------------------------------------------ escrever
def main():
    (ROOT / 'css').mkdir(exist_ok=True); (ROOT / 'js').mkdir(exist_ok=True)
    hivehub = (Path(__file__).parent / 'comp-hivehub.css').read_text(encoding='utf-8')
    (ROOT / 'css' / 'site.css').write_text(base_css + '\n.visually-hidden{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}\n' + hivehub + SITE_CSS, encoding='utf-8')
    (ROOT / 'js' / 'site.js').write_text(SITE_JS.replace('__WHATSAPP__', WHATSAPP), encoding='utf-8')
    (ROOT / 'js' / 'chrome-cta.js').write_text(CTA_JS, encoding='utf-8')
    for lang in ('pt', 'en', 'es'):
        (ROOT / 'js' / ('book.js' if lang == 'pt' else f'book-{lang}.js')).write_text(book_js(lang), encoding='utf-8')
    pages = {'index.html': index()}
    pages.update({f'case-{p["slug"]}.html': case(i) for i, p in enumerate(PROJETOS)})
    for lang in ('en', 'es'): (ROOT / lang).mkdir(exist_ok=True)
    for name, html in pages.items():
        (ROOT / name).write_text(wa_links(html), encoding='utf-8')
        for lang in ('en', 'es'):
            (ROOT / lang / name).write_text(wa_links(localize(html, lang, name)), encoding='utf-8')
    if MISSING:
        print('SEM TRADUÇÃO (' + str(len(MISSING)) + '):'); [print('  ', repr(k), '<-', v) for k, v in MISSING.items()]
    old = ROOT / 'case.html'
    if old.exists(): old.unlink()          # o case genérico virou um por projeto
    fav = ROOT / 'assets' / 'favicon'; fav.mkdir(parents=True, exist_ok=True)
    for f in ('favicon.ico', 'favicon-32.png', 'apple-touch-icon.png', 'icon-192.png', 'icon-512.png'):
        shutil.copy(IDV / 'favicon' / f, fav / f)
    shutil.copy(IDV / 'og-image.png', ROOT / 'assets' / 'og-image.png')
    (ROOT / 'assets' / 'projetos').mkdir(exist_ok=True)
    # versões de 800 px para a grade do livro (decodificar 1600 px no meio da rolagem dava um tranco)
    from PIL import Image
    for f in BOOK_SHOTS:
        src, dst = ROOT / 'assets' / 'projetos' / f'{f}.webp', ROOT / 'assets' / 'projetos' / f'{f}-800.webp'
        if not dst.exists() or dst.stat().st_mtime < src.stat().st_mtime:
            im = Image.open(src); im.resize((800, round(im.height * 800 / im.width)), Image.LANCZOS).save(dst, quality=82, method=6)
    seo_files(list(pages))
    # trava: nada do que vai para o ar pode citar referências de fora do projeto
    proibidos = [''.join(reversed(w)) for w in ('arbmu', 'nedlah', 'thgisthron', 'metsys-ngised')]
    for f in ROOT.rglob('*'):
        if f.suffix in ('.html', '.css', '.js', '.txt', '.xml') and '_build' not in f.parts:
            low = f.read_text(encoding='utf-8').lower()
            achados = [w for w in proibidos if w in low]
            assert not achados, f'{f.relative_to(ROOT)} cita {achados}'
    print('ok')

if __name__ == '__main__':
    main()
