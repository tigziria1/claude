"""
Génère les pages « Articles » du site TS Impact.

Usage (depuis la racine du projet) :  python3 outils/generer-articles.py

- Lit les textes dans outils/articles/<slug>.html
- Écrit site/articles/<slug>.html et site/articles/index.html
- Met à jour le bloc « Conseils » de site/index.html (entre les marqueurs ARTICLES)
- Réécrit site/sitemap.xml

Pour ajouter un article : créer outils/articles/<slug>.html puis l'ajouter à ARTICLES ci-dessous.
"""
import html
import json
import pathlib
import re

RACINE = pathlib.Path(__file__).resolve().parent.parent
SITE = RACINE / 'site'
TEXTES = RACINE / 'outils' / 'articles'
DOMAINE = 'https://tsimpact.fr'

ARTICLES = [
    {
        'slug': 'prix-site-internet-caen',
        'titre': 'Combien coûte un site internet à Caen et en Normandie ?',
        'titre_seo': 'Prix d\'un site internet à Caen et en Normandie | TS Impact',
        'description': 'Prix d\'un site vitrine à Caen et en Normandie : ce qui fait varier le devis, les coûts après la mise en ligne et les 5 questions à poser avant de signer.',
        'categorie': 'Site internet',
        'resume': 'Ce qui fait varier un devis, les frais après la mise en ligne, et les 5 questions à poser avant de signer.',
        'mots_cles': ['prix site internet Caen', 'création site internet Normandie', 'site vitrine Calvados', 'agence web Caen'],
        'date': '2026-12-08',
    },
    {
        'slug': 'fiche-google-caen',
        'titre': 'Fiche Google : le guide pour les artisans et commerces de Caen',
        'titre_seo': 'Fiche Google à Caen : guide pour artisans et commerces',
        'description': 'Créer et optimiser sa fiche Google Business Profile, artisan ou commerçant à Caen et en Normandie : étapes, réglages clés, avis, erreurs à éviter.',
        'categorie': 'Fiche Google',
        'resume': 'Créer, vérifier et optimiser sa fiche Google Business Profile pour apparaître sur la carte, à Caen et dans le Calvados.',
        'mots_cles': ['fiche Google Caen', 'Google Business Profile Normandie', 'Google Maps artisan Calvados', 'avis Google'],
        'date': '2026-12-08',
    },
    {
        'slug': 'referencement-local-normandie',
        'titre': 'Référencement local en Normandie : être trouvé sur « métier + ville »',
        'titre_seo': 'Référencement local en Normandie : le guide des TPE',
        'description': 'Comment apparaître sur Google quand un client cherche « plombier Caen » ou « fleuriste Bayeux » : les bases du référencement local pour les TPE de Normandie.',
        'categorie': 'Référencement',
        'resume': 'Site, zone d\'intervention, données structurées, mentions locales : les bases pour être trouvé à Caen et en Normandie.',
        'mots_cles': ['référencement local Normandie', 'SEO local Caen', 'référencement Calvados', 'être trouvé sur Google'],
        'date': '2026-12-08',
    },
    {
        'slug': 'google-ads-artisans-normandie',
        'titre': 'Google Ads pour artisans et TPE en Normandie : par où commencer ?',
        'titre_seo': 'Google Ads pour artisans et TPE en Normandie | TS Impact',
        'description': 'Lancer une campagne Google Ads rentable à Caen et en Normandie : ciblage géographique, mots-clés, annonces, suivi des appels, budget et erreurs fréquentes.',
        'categorie': 'Google Ads',
        'resume': 'Ciblage géographique, mots-clés, suivi des appels, budget : les réglages essentiels pour une campagne locale rentable.',
        'mots_cles': ['Google Ads Caen', 'publicité Google Normandie', 'Google Ads artisan', 'campagne locale Calvados'],
        'date': '2026-12-08',
    },
    {
        'slug': 'reseaux-sociaux-commerce-caen',
        'titre': 'Réseaux sociaux pour commerçants et artisans de Caen : quoi publier, et où ?',
        'titre_seo': 'Réseaux sociaux pour commerces et artisans à Caen',
        'description': 'Facebook, Instagram, Google, LinkedIn : choisir ses réseaux, trouver quoi publier et à quel rythme quand on est une TPE à Caen ou en Normandie.',
        'categorie': 'Réseaux sociaux',
        'resume': 'Choisir ses réseaux, trouver des idées de publications et tenir un rythme réaliste quand on est une TPE normande.',
        'mots_cles': ['réseaux sociaux Caen', 'community manager Normandie', 'Facebook Instagram commerce', 'TPE Calvados'],
        'date': '2026-12-08',
    },
    {
        'slug': 'assistants-ia-entreprise-locale',
        'titre': 'ChatGPT et assistants IA : comment une entreprise locale normande peut y être citée',
        'titre_seo': 'Être cité par ChatGPT : guide des entreprises normandes',
        'description': 'Vos clients interrogent ChatGPT ou Gemini. Comment rendre votre entreprise de Caen ou de Normandie visible dans les réponses des assistants IA.',
        'categorie': 'IA & visibilité',
        'resume': 'Comment les assistants IA trouvent leurs réponses, et ce qu\'une entreprise de Caen peut faire pour y apparaître.',
        'mots_cles': ['ChatGPT entreprise locale', 'visibilité IA Normandie', 'référencement IA Caen', 'GEO'],
        'date': '2026-12-08',
    },
]
ACCUEIL = ['prix-site-internet-caen', 'fiche-google-caen', 'referencement-local-normandie']

MOIS = ['janvier', 'février', 'mars', 'avril', 'mai', 'juin', 'juillet', 'août',
        'septembre', 'octobre', 'novembre', 'décembre']

TEL_SVG = '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1.9.4 1.8.7 2.7a2 2 0 0 1-.5 2.1L8 9.8a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.7.7a2 2 0 0 1 1.7 2z"></path></svg>'
FLECHE = '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12h14"></path><path d="M13 6l6 6-6 6"></path></svg>'

ORGANISATION = {
    '@type': 'ProfessionalService',
    '@id': DOMAINE + '/#entreprise',
    'name': 'TS Impact',
    'url': DOMAINE + '/',
    'logo': DOMAINE + '/apple-touch-icon.png',
}


def e(texte):
    return html.escape(texte, quote=True)


def date_fr(iso):
    a, m, j = iso.split('-')
    return f'{int(j)} {MOIS[int(m) - 1]} {a}'


def temps_lecture(corps):
    mots = len(re.sub(r'<[^>]+>', ' ', corps).split())
    return max(1, round(mots / 200))


def tete(titre, description, canonical, og_type='website', jsonld=None):
    bloc = ''
    if jsonld:
        bloc = '\n<script type="application/ld+json">\n' + json.dumps(jsonld, ensure_ascii=False, indent=2) + '\n</script>'
    return f'''<!doctype html>
<html lang="fr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(titre)}</title>
<meta name="description" content="{e(description)}">
<link rel="canonical" href="{canonical}">
<meta name="theme-color" content="#0B1B33">
<link rel="preload" href="/fonts/inter.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="/fonts/bricolage-grotesque.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/styles.css">
<link rel="icon" href="/favicon.ico" sizes="32x32">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<meta property="og:type" content="{og_type}">
<meta property="og:locale" content="fr_FR">
<meta property="og:site_name" content="TS Impact">
<meta property="og:title" content="{e(titre)}">
<meta property="og:description" content="{e(description)}">
<meta property="og:url" content="{canonical}">
<meta property="og:image" content="{DOMAINE}/og-image.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">{bloc}
</head>
<body>
<a class="lien-evitement" href="#contenu">Aller au contenu</a>

<header class="entete fonce">
<div class="entete__barre">
<a href="/" class="logo">
<span class="logo__carre" aria-hidden="true">TS</span>
<span class="logo__texte"><span class="logo__nom">TS Impact</span><span class="logo__slogan">Web &amp; visibilité · Caen</span></span>
</a>
<nav class="nav-principale" aria-label="Navigation principale">
<a href="/#offres">Offres et prix</a>
<a href="/#methode">Méthode</a>
<a href="/#zone">Zone d'intervention</a>
<a href="/#faq">Questions</a>
<a href="/articles/">Articles</a>
</nav>
<div class="entete__actions">
<a href="tel:+33613026045" class="lien-tel">{TEL_SVG}06 13 02 60 45</a>
<a href="/#audit" class="btn btn--accent btn--petit">Audit gratuit</a>
</div>
</div>
</header>
'''


PIED = '''
<footer class="pied fonce">
<div class="pied__grille">
<div class="pied__marque">
<p class="pied__nom">TS Impact</p>
<p class="pied__desc">Agence web à Caen : création de site internet, fiche Google, gestion des réseaux sociaux et campagnes Google Ads pour les artisans, commerçants et TPE du Calvados.</p>
</div>
<nav class="pied__liens" aria-label="Liens du pied de page">
<a href="/#offres">Offres et prix</a>
<a href="/#audit">Audit gratuit</a>
<a href="/articles/">Articles</a>
<a href="/#contact">Contact</a>
<a href="/mentions-legales">Mentions légales</a>
<a href="/confidentialite">Confidentialité</a>
</nav>
<p class="pied__copyright">© 2026 TS Impact · 14 avenue de Thiès, 14000 Caen · <a href="tel:+33613026045">06 13 02 60 45</a></p>
</div>
</footer>
</body>
</html>
'''


def carte(a, niveau='h3'):
    return f'''<li class="carte-article">
<p class="carte-article__categorie">{e(a['categorie'])}</p>
<{niveau} class="carte-article__titre"><a href="/articles/{a['slug']}">{e(a['titre'])}</a></{niveau}>
<p class="carte-article__resume">{e(a['resume'])}</p>
<p class="carte-article__lire" aria-hidden="true">Lire l'article {FLECHE}</p>
</li>'''


def fil_ariane(elements):
    items = []
    for i, (nom, url) in enumerate(elements):
        if url and i < len(elements) - 1:
            items.append(f'<li><a href="{url}">{e(nom)}</a></li>')
        else:
            items.append(f'<li aria-current="page">{e(nom)}</li>')
    return '<nav class="fil-ariane" aria-label="Fil d\'Ariane"><ol>' + ''.join(items) + '</ol></nav>'


def breadcrumb_ld(elements):
    return {
        '@type': 'BreadcrumbList',
        'itemListElement': [
            {'@type': 'ListItem', 'position': i + 1, 'name': nom, 'item': DOMAINE + url}
            for i, (nom, url) in enumerate(elements)
        ],
    }


def page_article(a, autres):
    corps = (TEXTES / f"{a['slug']}.html").read_text(encoding='utf-8').strip()
    url = f"{DOMAINE}/articles/{a['slug']}"
    minutes = temps_lecture(corps)
    ariane = [('Accueil', '/'), ('Articles', '/articles/'), (a['titre'], f"/articles/{a['slug']}")]
    jsonld = {
        '@context': 'https://schema.org',
        '@graph': [
            {
                '@type': 'BlogPosting',
                '@id': url + '#article',
                'headline': a['titre'],
                'description': a['description'],
                'inLanguage': 'fr-FR',
                'datePublished': a['date'],
                'dateModified': a['date'],
                'mainEntityOfPage': url,
                'image': DOMAINE + '/og-image.png',
                'articleSection': a['categorie'],
                'keywords': a['mots_cles'],
                'author': ORGANISATION,
                'publisher': ORGANISATION,
                'about': {'@type': 'Place', 'name': 'Caen, Calvados, Normandie'},
            },
            breadcrumb_ld(ariane),
        ],
    }
    cartes = '\n'.join(carte(x) for x in autres)
    return tete(a['titre_seo'], a['description'], url, 'article', jsonld) + f'''
<main id="contenu">
<div class="section-marine fonce">
<div class="page-titre">
{fil_ariane(ariane)}
<p class="article-meta"><span class="etiquette-article">{e(a['categorie'])}</span><span>Publié le <time datetime="{a['date']}">{date_fr(a['date'])}</time></span><span>Lecture : {minutes} min</span></p>
<h1>{e(a['titre'])}</h1>
</div>
</div>

<article class="article">
{corps}

<aside class="cta-article" aria-labelledby="cta-{a['slug']}">
<p class="cta-article__titre" id="cta-{a['slug']}">Vous voulez savoir où vous en êtes ?</p>
<p>Recevez votre audit de visibilité Google, offert et sans engagement : comment vos clients vous trouvent aujourd'hui, ce que font vos concurrents à Caen, et les trois actions à mener en premier.</p>
<div class="boutons">
<a href="/#audit" class="btn btn--marine btn--grand">Demander mon audit gratuit</a>
<a href="tel:+33613026045" class="btn btn--contour-marine">Appeler le 06 13 02 60 45</a>
</div>
</aside>
</article>

<section class="a-lire-aussi" aria-labelledby="a-lire-aussi">
<div class="conteneur conseils">
<h2 id="a-lire-aussi" class="a-lire-aussi__titre">À lire aussi</h2>
<ul class="cartes-articles">
{cartes}
</ul>
</div>
</section>
</main>
''' + PIED


def page_liste():
    url = DOMAINE + '/articles/'
    titre = 'Conseils web à Caen et en Normandie | TS Impact'
    description = 'Guides pratiques pour artisans, commerçants et TPE de Caen et de Normandie : site internet, fiche Google, référencement local, Google Ads, réseaux sociaux.'
    ariane = [('Accueil', '/'), ('Articles', '/articles/')]
    jsonld = {
        '@context': 'https://schema.org',
        '@graph': [
            {
                '@type': 'Blog',
                '@id': url + '#blog',
                'name': 'Les conseils de TS Impact',
                'description': description,
                'url': url,
                'inLanguage': 'fr-FR',
                'publisher': ORGANISATION,
                'blogPost': [
                    {'@type': 'BlogPosting', 'headline': a['titre'], 'url': f"{DOMAINE}/articles/{a['slug']}", 'datePublished': a['date']}
                    for a in ARTICLES
                ],
            },
            breadcrumb_ld(ariane),
        ],
    }
    cartes = '\n'.join(carte(a, 'h2') for a in ARTICLES)
    return tete(titre, description, url, 'website', jsonld) + f'''
<main id="contenu">
<div class="section-marine fonce">
<div class="page-titre">
{fil_ariane(ariane)}
<h1>Conseils web pour les entreprises de Caen et de Normandie</h1>
<p>Site internet, fiche Google, référencement local, Google Ads, réseaux sociaux : des guides pratiques, sans jargon, pour les artisans, commerçants et TPE du Calvados et de Normandie.</p>
</div>
</div>

<section class="section-grise" aria-label="Tous les articles">
<div class="conteneur conseils">
<ul class="cartes-articles">
{cartes}
</ul>
</div>
</section>
</main>
''' + PIED


def bloc_accueil():
    choisis = [a for slug in ACCUEIL for a in ARTICLES if a['slug'] == slug]
    cartes = '\n'.join(carte(a) for a in choisis)
    return f'''<!-- ARTICLES:DEBUT (généré par outils/generer-articles.py) -->
<section id="conseils" class="section-grise" aria-labelledby="titre-conseils">
<div class="conteneur conseils">
<div class="conseils__entete">
<div class="intro-section">
<p class="surtitre">Conseils</p>
<h2 id="titre-conseils" class="titre-section">Nos conseils pour être trouvé à Caen et en Normandie.</h2>
</div>
<a href="/articles/" class="lien-fleche">Tous les articles {FLECHE}</a>
</div>
<ul class="cartes-articles">
{cartes}
</ul>
</div>
</section>
<!-- ARTICLES:FIN -->'''


def sitemap():
    urls = [('/', '2026-12-08'), ('/articles/', max(a['date'] for a in ARTICLES))]
    urls += [(f"/articles/{a['slug']}", a['date']) for a in ARTICLES]
    urls += [('/mentions-legales', '2026-12-08'), ('/confidentialite', '2026-12-08')]
    lignes = ''.join(f'  <url>\n    <loc>{DOMAINE}{u}</loc>\n    <lastmod>{d}</lastmod>\n  </url>\n' for u, d in urls)
    return f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{lignes}</urlset>\n'


def main():
    dossier = SITE / 'articles'
    dossier.mkdir(exist_ok=True)
    for i, a in enumerate(ARTICLES):
        autres = [ARTICLES[(i + k) % len(ARTICLES)] for k in (1, 2, 3)]
        (dossier / f"{a['slug']}.html").write_text(page_article(a, autres), encoding='utf-8')
    (dossier / 'index.html').write_text(page_liste(), encoding='utf-8')

    accueil = SITE / 'index.html'
    contenu = accueil.read_text(encoding='utf-8')
    motif = re.compile(r'<!-- ARTICLES:DEBUT.*?<!-- ARTICLES:FIN -->', re.S)
    if not motif.search(contenu):
        raise SystemExit('Marqueurs ARTICLES introuvables dans site/index.html')
    accueil.write_text(motif.sub(lambda _: bloc_accueil(), contenu), encoding='utf-8')

    (SITE / 'sitemap.xml').write_text(sitemap(), encoding='utf-8')
    print(f'{len(ARTICLES)} articles générés.')


if __name__ == '__main__':
    main()
