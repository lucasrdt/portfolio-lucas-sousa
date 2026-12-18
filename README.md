# Lucas Sousa · Portfólio

Site pessoal de Lucas Sousa, engenheiro de software: sites, sistemas sob medida, apps e automações.
Estático, em três idiomas (português, inglês e espanhol), com quatro cases de projetos reais.

## Estrutura

```
_build/            gerador do site (não precisa ir para a hospedagem)
  build_site.py    conteúdo, HTML, CSS das seções e geração das páginas
  i18n.py          traduções para inglês e espanhol
  base.css/.js     base visual: tokens, menu, FAQ e rodapé
  comp-*.js/.css   componentes: colmeia, hub de integrações e livro 3D
  cta-metal.js     botão com anel de metal (WebGL)
  icons/  marca/   ícones das tecnologias, símbolo, favicons e imagem de prévia
assets/            imagens dos projetos, favicons e prévias para redes sociais
css/  js/          arquivos gerados
en/  es/           versões em inglês e espanhol (geradas)
index.html         home em português (gerada)
case-*.html        um case por projeto (gerados)
404.html  robots.txt  sitemap.xml
```

## Como gerar

Requer Python 3.12 e Pillow (`pip install pillow`).

```
python _build/build_site.py
```

O comando regenera todas as páginas, o CSS, o JS, o sitemap e as prévias, e termina com `ok`.

- **Mudar um texto:** edite em `_build/build_site.py`. Se for texto visível, o build lista o que ficou sem tradução; acrescente a frase em `_build/i18n.py`.
- **Domínio:** troque `SITE_URL` em `_build/build_site.py` e rode o build (canonical, hreflang, sitemap e prévias usam esse valor).

## Publicação

No ar em https://lucassousa.dev, pela Cloudflare (Workers com arquivos estáticos): cada push na `main` publica de novo.
`wrangler.jsonc` define o deploy, e `.assetsignore` deixa `_build/` e os arquivos do repositório fora do site.

## Tecnologias

HTML, CSS e JavaScript sem framework. Livro 3D com Three.js e GSAP ScrollTrigger, carregados só no desktop com WebGL.
