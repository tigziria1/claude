"""
Génère les pages « Articles » et « Services » du site TS Impact.

Usage (depuis la racine du projet) :  python3 outils/generer-articles.py

- Lit les textes dans outils/articles/<slug>.html
- Écrit site/articles/<slug>.html et site/articles/index.html
- Met à jour le bloc « Conseils » de site/index.html (entre les marqueurs ARTICLES)
- Lit les textes dans outils/services/<slug>.html et écrit site/services/<slug>.html
- Réécrit site/sitemap.xml

Pour ajouter un article : créer outils/articles/<slug>.html puis l'ajouter à ARTICLES ci-dessous.
Pour ajouter un service : créer outils/services/<slug>.html puis l'ajouter à SERVICES ci-dessous.
"""
import html
import json
import pathlib
import re

RACINE = pathlib.Path(__file__).resolve().parent.parent
SITE = RACINE / 'site'
TEXTES = RACINE / 'outils' / 'articles'
TEXTES_SERVICES = RACINE / 'outils' / 'services'
DOMAINE = 'https://tsimpact.fr'

ARTICLES = [
    {
        'slug': 'prix-site-internet-caen',
        'service': 'creation-site-internet-caen',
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
        'service': 'fiche-google-referencement-local-caen',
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
        'service': 'fiche-google-referencement-local-caen',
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
        'service': 'google-ads-caen',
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
        'service': 'gestion-reseaux-sociaux-caen',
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
        'service': 'fiche-google-referencement-local-caen',
        'titre': 'ChatGPT et assistants IA : comment une entreprise locale normande peut y être citée',
        'titre_seo': 'Être cité par ChatGPT : guide des entreprises normandes',
        'description': 'Vos clients interrogent ChatGPT ou Gemini. Comment rendre votre entreprise de Caen ou de Normandie visible dans les réponses des assistants IA.',
        'categorie': 'IA & visibilité',
        'resume': 'Comment les assistants IA trouvent leurs réponses, et ce qu\'une entreprise de Caen peut faire pour y apparaître.',
        'mots_cles': ['ChatGPT entreprise locale', 'visibilité IA Normandie', 'référencement IA Caen', 'GEO'],
        'date': '2026-12-08',
    },
]
SERVICES = [
    {
        'slug': 'creation-site-internet-caen',
        'nom': 'Création de site internet',
        'titre': 'Création de site internet à Caen',
        'titre_seo': 'Création de site internet à Caen dès 299 € | TS Impact',
        'description': 'Création de site internet à Caen et dans le Calvados : site vitrine dès 299 € TTC, payé une fois, à votre nom, pensé pour être trouvé sur Google.',
        'intro': 'Des sites vitrines clairs, rapides et pensés pour Google, pour les artisans, commerçants et TPE de Caen et du Calvados. Prix affichés, sans abonnement.',
        'prix': 'Dès 299 € TTC, payé une fois',
        'prix_ld': {'price': 299, 'minPrice': 299, 'priceCurrency': 'EUR', 'valueAddedTaxIncluded': True},
        'type_service': 'Création de site internet',
        'articles': ['prix-site-internet-caen', 'referencement-local-normandie', 'assistants-ia-entreprise-locale'],
        'faq': [
            ('Combien coûte la création d\'un site internet à Caen ?', 'Chez TS Impact, le site vitrine simple est à 299 € TTC et le Pack Visibilité locale, fiche Google comprise, à 999 € TTC. Payés une fois, sans abonnement, avec une garantie de 2 mois.'),
            ('Combien de temps faut-il pour créer mon site ?', 'Le site vitrine à 299 € est en ligne 48 h après réception de vos contenus ; un site sur mesure, 3 à 4 semaines. Vous validez la maquette avant la construction, et rien n\'est mis en ligne sans votre accord.'),
            ('Je n\'ai ni textes ni photos. C\'est grave ?', 'Non. On rédige les textes avec vous lors du premier rendez-vous, et on peut faire les photos sur place, à Caen.'),
            ('Le site m\'appartient-il vraiment ?', 'Oui. Le site, le nom de domaine et tous les accès sont à votre nom, et c\'est écrit dans le devis.'),
            ('Mon site sera-t-il visible sur Google tout de suite ?', 'Google met en général quelques jours à quelques semaines pour découvrir un nouveau site. Monter dans les résultats sur « votre métier + Caen » se construit ensuite sur plusieurs mois. Une fiche Google bien remplie accélère souvent la visibilité locale.'),
        ],
    },
    {
        'slug': 'fiche-google-referencement-local-caen',
        'nom': 'Fiche Google et référencement local',
        'titre': 'Fiche Google et référencement local à Caen',
        'titre_seo': 'Fiche Google et référencement local à Caen | TS Impact',
        'description': 'Référencement local à Caen : fiche Google optimisée, avis, site pensé pour « votre métier + Caen ». Pour apparaître sur Google Maps dans le Calvados.',
        'intro': 'Apparaître sur Google Maps et dans les premiers résultats quand un client cherche votre métier à Caen ou dans le Calvados : fiche Google, avis, site optimisé.',
        'prix': 'Compris dans le Pack Visibilité locale à 999 € TTC',
        'prix_ld': {'price': 999, 'priceCurrency': 'EUR', 'valueAddedTaxIncluded': True},
        'type_service': 'Référencement local',
        'articles': ['fiche-google-caen', 'referencement-local-normandie', 'assistants-ia-entreprise-locale'],
        'faq': [
            ('Combien de temps pour apparaître sur Google Maps ?', 'Il faut d\'abord que Google vérifie votre fiche, ce qui peut prendre de quelques jours à quelques semaines selon la méthode qu\'il demande. Votre position dépend ensuite de la pertinence de votre fiche, de la distance avec le client et de votre notoriété.'),
            ('Pouvez-vous garantir la première place sur Google ?', 'Non, et personne ne le peut : c\'est Google qui décide. Notre travail est de rendre votre présence complète, cohérente et active pour vous donner les meilleures chances.'),
            ('Je n\'ai pas de local qui reçoit des clients. Puis-je avoir une fiche Google ?', 'Oui. Une entreprise qui se déplace chez ses clients peut masquer son adresse et indiquer une zone desservie, par exemple Caen et les communes alentour.'),
            ('Je n\'ai encore aucun avis. Comment faire ?', 'Commencez par demander un avis à vos clients satisfaits récents, avec un lien direct vers votre fiche. N\'achetez jamais d\'avis : c\'est interdit par Google et cela peut faire suspendre votre fiche.'),
        ],
    },
    {
        'slug': 'gestion-reseaux-sociaux-caen',
        'nom': 'Gestion des réseaux sociaux',
        'titre': 'Gestion des réseaux sociaux à Caen',
        'titre_seo': 'Gestion des réseaux sociaux à Caen | TS Impact',
        'description': 'Gestion de vos réseaux sociaux à Caen : ligne éditoriale, visuels, publications régulières et réponses aux messages. Dès 140 € TTC par mois.',
        'intro': 'Des réseaux sociaux vivants qui montrent votre savoir-faire et rassurent vos clients de Caen et du Calvados, sans y passer vos soirées.',
        'prix': 'Dès 140 € TTC par mois',
        'prix_ld': {'price': 140, 'minPrice': 140, 'priceCurrency': 'EUR', 'valueAddedTaxIncluded': True, 'unitText': 'MON'},
        'type_service': 'Gestion des réseaux sociaux',
        'articles': ['reseaux-sociaux-commerce-caen', 'fiche-google-caen', 'assistants-ia-entreprise-locale'],
        'faq': [
            ('Pourquoi un engagement de 3 mois ?', 'Une présence sur les réseaux sociaux se construit dans la durée : il faut quelques mois de publications régulières pour que votre communauté locale vous identifie. Après 3 mois, vous continuez au mois.'),
            ('Sur quels réseaux serai-je présent ?', 'On choisit ensemble les réseaux où se trouvent vos clients : souvent Facebook et Instagram pour une entreprise locale, LinkedIn si vous travaillez avec des entreprises.'),
            ('Dois-je fournir les photos ?', 'Vous nous envoyez vos photos de chantiers, de réalisations ou de la vie de l\'entreprise, et on peut aussi venir en faire sur place, à Caen. On s\'occupe des visuels et des textes.'),
            ('Mes comptes restent-ils à mon nom ?', 'Oui. Vos comptes et tous les accès restent à votre nom.'),
        ],
    },
    {
        'slug': 'google-ads-caen',
        'nom': 'Campagnes Google Ads',
        'titre': 'Campagnes Google Ads à Caen',
        'titre_seo': 'Campagnes Google Ads à Caen dès 150 €/mois | TS Impact',
        'description': 'Campagnes Google Ads ciblées sur Caen et le Calvados pour artisans, commerçants et TPE : annonces, suivi des appels, réglages continus. Dès 150 € TTC/mois.',
        'intro': 'Apparaître en haut de Google auprès des personnes qui cherchent votre métier à Caen, avec des campagnes ciblées et un suivi des appels.',
        'prix': 'Dès 150 € TTC par mois, hors budget publicitaire',
        'prix_ld': {'price': 150, 'minPrice': 150, 'priceCurrency': 'EUR', 'valueAddedTaxIncluded': True, 'unitText': 'MON'},
        'type_service': 'Publicité Google Ads',
        'articles': ['google-ads-artisans-normandie', 'referencement-local-normandie', 'prix-site-internet-caen'],
        'faq': [
            ('Quel budget publicitaire prévoir ?', 'C\'est vous qui fixez votre budget, payé directement à Google, en plus de notre accompagnement à partir de 150 € TTC par mois. On vous conseille un montant de départ adapté à votre métier, à votre zone et à la concurrence locale.'),
            ('Quand mes annonces seront-elles visibles ?', 'Les annonces peuvent s\'afficher dès qu\'elles sont validées par Google. Il faut ensuite quelques semaines de résultats pour ajuster les réglages et améliorer la qualité des contacts.'),
            ('Suis-je engagé sur la durée ?', 'Non. Seule la gestion des réseaux sociaux demande un engagement de 3 mois, le temps de voir des résultats.'),
            ('Le compte Google Ads est-il à mon nom ?', 'Oui. Le compte Google Ads est à votre nom : vous gardez la main sur votre budget et l\'historique de vos campagnes.'),
        ],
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
    'logo': DOMAINE + '/logo-512.png',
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
<link rel="icon" href="/favicon-192.png" type="image/png" sizes="192x192">
<link rel="icon" href="/favicon.ico" sizes="48x48">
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
<a href="/#contact" class="btn btn--accent btn--petit">Être rappelé</a>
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
<a href="/articles/">Articles</a>
<a href="/#contact">Contact</a>
<a href="/mentions-legales">Mentions légales</a>
<a href="/confidentialite">Confidentialité</a>
</nav>
<nav class="pied__liens pied__services" aria-label="Nos services">
<a href="/site-internet-299-euros">Site internet à 299 € TTC</a>
<a href="/services/creation-site-internet-caen">Création de site internet à Caen</a>
<a href="/services/fiche-google-referencement-local-caen">Fiche Google et référencement local</a>
<a href="/services/gestion-reseaux-sociaux-caen">Gestion des réseaux sociaux</a>
<a href="/services/google-ads-caen">Google Ads à Caen</a>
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
<a href="/#contact" class="btn btn--marine btn--grand">Demander mon audit gratuit</a>
<a href="tel:+33613026045" class="btn btn--contour-marine">Appeler le 06 13 02 60 45</a>
</div>
{lien_service(a)}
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


def service_par_slug(slug):
    return next(s for s in SERVICES if s['slug'] == slug)


def lien_service(a):
    if not a.get('service'):
        return ''
    s = service_par_slug(a['service'])
    return f'<p class="cta-article__lien">Découvrir notre offre : <a href="/services/{s["slug"]}">{e(s["titre"])}</a></p>'


def formulaire_devis(s):
    ident = s['slug']
    return f'''<section id="devis" class="section-marine fonce" aria-labelledby="titre-devis">
<div class="conteneur contact">
<div class="contact__texte">
<h2 id="titre-devis" class="titre-grand">Demandez votre devis gratuit, <span class="jaune">on vous rappelle sous 24 h ouvrées.</span></h2>
<p class="contact__intro">Décrivez votre projet : on vous rappelle sous 24 h ouvrées pour en parler, sans engagement. Premier rendez-vous gratuit, chez vous ou autour d'un café à Caen.</p>
<ul class="coordonnees">
<li><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 22s7-6.2 7-12a7 7 0 0 0-14 0c0 5.8 7 12 7 12z"></path><circle cx="12" cy="10" r="2.5"></circle></svg>14 avenue de Thiès, 14000 Caen</li>
<li>{TEL_SVG.replace('width="18" height="18"', 'width="20" height="20"')}<a href="tel:+33613026045">06 13 02 60 45</a></li>
</ul>
</div>
<div class="carte-form">
<div id="devis-form">
<form class="formulaire js-formulaire" data-merci="devis-merci" novalidate>
<p class="formulaire__titre">Ma demande de devis</p>
<input type="hidden" name="formulaire" value="Devis – {e(s['nom'])}">
<input type="checkbox" name="botcheck" class="piege" tabindex="-1" autocomplete="off">
<div class="champs">
<div class="champ"><label for="d-nom">Votre nom</label><input id="d-nom" name="nom" type="text" autocomplete="name" placeholder="Prénom Nom"></div>
<div class="champ"><label for="d-metier">Votre métier</label><input id="d-metier" name="metier" type="text" placeholder="Plombier, fleuriste, kiné…"></div>
</div>
<div class="champs">
<div class="champ"><label for="d-tel">Téléphone</label><input id="d-tel" name="telephone" type="tel" autocomplete="tel" placeholder="06 00 00 00 00"></div>
<div class="champ"><label for="d-email">E-mail</label><input id="d-email" name="email" type="email" autocomplete="email" placeholder="vous@exemple.fr"></div>
</div>
<div class="champ"><label for="d-message">Votre demande</label><textarea id="d-message" name="message" rows="5" placeholder="Décrivez votre projet : votre activité, ce que vous attendez, vos délais…"></textarea></div>
<p class="form-erreur" role="alert"></p>
<button type="submit" class="btn btn-envoi">Envoyer ma demande</button>
<p class="form-mention">Vos coordonnées servent uniquement à vous recontacter au sujet de votre demande. <a href="/confidentialite">Confidentialité</a></p>
</form>
</div>
<div id="devis-merci" hidden>
<div class="merci">
<span class="merci__icone" aria-hidden="true"><svg width="26" height="26" viewBox="0 0 24 24" fill="none" stroke="#0B1B33" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12l5 5L20 7"></path></svg></span>
<p class="merci__titre" tabindex="-1">Merci, c'est noté !</p>
<p class="merci__texte">On vous rappelle sous 24 h ouvrées au sujet de votre demande.</p>
</div>
</div>
</div>
</div>
</section>'''


def page_service(s):
    corps = (TEXTES_SERVICES / f"{s['slug']}.html").read_text(encoding='utf-8').strip()
    url = f"{DOMAINE}/services/{s['slug']}"
    ariane = [('Accueil', '/'), (s['titre'], f"/services/{s['slug']}")]
    prix = dict(s['prix_ld'])
    unite = prix.pop('unitText', None)
    spec = {'@type': 'UnitPriceSpecification' if unite else 'PriceSpecification', **prix}
    if unite:
        spec['unitText'] = unite
    jsonld = {
        '@context': 'https://schema.org',
        '@graph': [
            {
                '@type': 'Service',
                '@id': url + '#service',
                'name': s['titre'],
                'serviceType': s['type_service'],
                'description': s['description'],
                'url': url,
                'inLanguage': 'fr-FR',
                'provider': {'@id': DOMAINE + '/#entreprise'},
                'areaServed': [
                    {'@type': 'City', 'name': 'Caen'},
                    {'@type': 'AdministrativeArea', 'name': 'Calvados'},
                    {'@type': 'AdministrativeArea', 'name': 'Normandie'},
                ],
                'offers': {'@type': 'Offer', 'url': url, 'priceCurrency': 'EUR', 'priceSpecification': spec},
            },
            {
                '@type': 'ProfessionalService',
                '@id': DOMAINE + '/#entreprise',
                'name': 'TS Impact',
                'url': DOMAINE + '/',
                'telephone': '+33613026045',
                'address': {
                    '@type': 'PostalAddress',
                    'streetAddress': '14 avenue de Thiès',
                    'postalCode': '14000',
                    'addressLocality': 'Caen',
                    'addressRegion': 'Normandie',
                    'addressCountry': 'FR',
                },
            },
            {
                '@type': 'FAQPage',
                '@id': url + '#faq',
                'mainEntity': [
                    {'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': r}}
                    for q, r in s['faq']
                ],
            },
            breadcrumb_ld(ariane),
        ],
    }
    faq = '\n'.join(f'<h3>{e(q)}</h3>\n<p>{e(r)}</p>' for q, r in s['faq'])
    lies = [a for slug in s['articles'] for a in ARTICLES if a['slug'] == slug]
    cartes = '\n'.join(carte(a) for a in lies)
    autres = '\n'.join(
        f'<li><a href="/services/{x["slug"]}">{e(x["titre"])}</a></li>' for x in SERVICES if x is not s
    )
    return tete(s['titre_seo'], s['description'], url, 'website', jsonld) + f'''
<main id="contenu">
<div class="section-marine fonce">
<div class="page-titre">
{fil_ariane(ariane)}
<h1>{e(s['titre'])}</h1>
<p>{e(s['intro'])}</p>
<p class="page-titre__prix">{e(s['prix'])}</p>
<div class="boutons">
<a href="#devis" class="btn btn--accent btn--grand">Demander un devis</a>
<a href="tel:+33613026045" class="btn btn--contour-clair">Appeler le 06 13 02 60 45</a>
</div>
</div>
</div>

<article class="article">
{corps}

<h2>Questions fréquentes</h2>
{faq}

<h2>Nos autres services à Caen</h2>
<ul>
{autres}
</ul>
</article>

{formulaire_devis(s)}

<section class="a-lire-aussi" aria-labelledby="a-lire-aussi">
<div class="conteneur conseils">
<h2 id="a-lire-aussi" class="a-lire-aussi__titre">Nos conseils sur le sujet</h2>
<ul class="cartes-articles">
{cartes}
</ul>
</div>
</section>
</main>
<script src="/script.js" defer></script>
''' + PIED


# ---------------------------------------------------------------
# Page de l'offre « Site internet à 299 € » (page d'arrivée des annonces)
# ---------------------------------------------------------------
OFFRE_SLUG = 'site-internet-299-euros'

COCHE = '<span class="coche" aria-hidden="true"><svg width="12" height="12" viewBox="0 0 24 24" fill="none" stroke="#0B1B33" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12l5 5L20 7"></path></svg></span>'

OFFRE_GARANTIES = [
    ('Sans frais cachés', 'Le prix affiché est le prix payé : 299 € TTC, une seule fois. Tout ce qui est compris est écrit noir sur blanc.'),
    ('Sans abonnement', 'Aucun paiement mensuel chez TS Impact, aucun contrat de 24 mois. Vous payez votre site une fois, il est à vous.'),
    ('Satisfait ou remboursé', 'Pendant 14 jours après la mise en ligne, si votre site ne vous convient pas, on vous rembourse les 299 € sur simple demande.'),
    ('En ligne en 48 h', 'Votre site est en ligne 48 h après réception de vos contenus : textes, photos, logo.'),
]

OFFRE_COMPRIS = [
    'Un site vitrine jusqu\'à 5 pages',
    'Parfait sur mobile, tablette et ordinateur',
    'Vos services, vos horaires, vos coordonnées',
    'Un formulaire de contact et un bouton d\'appel',
    'Les réglages de base pour Google : titres, descriptions, adresse',
    'La mise en ligne et la prise en main expliquée',
    'Le site à votre nom : il vous appartient',
    'Une garantie technique de 2 mois après la mise en ligne',
]

OFFRE_FAQ = [
    ('Y a-t-il des frais après les 299 € ?', 'Pas chez TS Impact : aucun abonnement, aucun frais de maintenance obligatoire. Les seuls frais éventuels sont ceux de votre nom de domaine et de votre hébergement, à votre nom et payés directement par vous. On vous indique leur coût avant de commencer, et il existe des hébergements gratuits pour un site vitrine.'),
    ('Comment fonctionne le « satisfait ou remboursé » ?', 'Pendant les 14 jours qui suivent la mise en ligne, si votre site ne vous convient pas, vous nous le dites par téléphone ou par courrier, et on vous rembourse les 299 €.'),
    ('Les 48 h, c\'est vraiment possible ?', 'Oui, pour un site vitrine jusqu\'à 5 pages. Le délai démarre quand on a reçu vos contenus : textes, photos et logo. Pas de textes ? On les rédige avec vous lors du premier échange, puis le compteur de 48 h démarre.'),
    ('Pourquoi est-ce moins cher qu\'ailleurs ?', 'Un site vitrine de quelques pages n\'a pas besoin de coûter des milliers d\'euros. Avec TS Impact, vous avez un seul interlocuteur, sans intermédiaire, et pas d\'abonnement à rentabiliser : on vous fait un site simple, propre et efficace.'),
    ('Le site m\'appartient-il vraiment ?', 'Oui. Le site, le nom de domaine et tous les accès sont à votre nom. Si un jour vous changez de prestataire, vous partez avec votre site.'),
    ('Et si j\'ai besoin de plus de 5 pages ?', 'Dites-le-nous dans le formulaire : on en parle ensemble, et vous recevez un prix clair avant tout engagement.'),
]


def formulaire_offre():
    return f'''<div id="contact" class="carte-form hero__form">
<div id="offre-form">
<form class="formulaire js-formulaire" data-merci="offre-merci" novalidate>
<h2 class="formulaire__titre">Je veux mon site à 299 €</h2>
<p class="formulaire__intro">On vous rappelle sous 24 h ouvrées. Sans engagement.</p>
<input type="hidden" name="formulaire" value="Offre site internet à 299 €">
<input type="checkbox" name="botcheck" class="piege" tabindex="-1" autocomplete="off">
<div class="champs">
<div class="champ"><label for="o-nom">Nom</label><input id="o-nom" name="nom" type="text" autocomplete="family-name" placeholder="Votre nom"></div>
<div class="champ"><label for="o-prenom">Prénom</label><input id="o-prenom" name="prenom" type="text" autocomplete="given-name" placeholder="Votre prénom"></div>
</div>
<div class="champs">
<div class="champ"><label for="o-tel">Téléphone</label><input id="o-tel" name="telephone" type="tel" autocomplete="tel" placeholder="06 00 00 00 00"></div>
<div class="champ"><label for="o-email">E-mail</label><input id="o-email" name="email" type="email" autocomplete="email" placeholder="vous@exemple.fr"></div>
</div>
<div class="champ"><label for="o-metier">Métier</label><input id="o-metier" name="metier" type="text" placeholder="Plombier, fleuriste, kiné…"></div>
<div class="champ"><label for="o-message">Votre message</label><textarea id="o-message" name="message" rows="3" placeholder="Votre activité, ce que vous attendez de votre site…"></textarea></div>
<p class="form-erreur" role="alert"></p>
<button type="submit" class="btn btn-envoi">Envoyer</button>
<p class="form-mention">Vos coordonnées servent uniquement à vous recontacter au sujet de votre demande. <a href="/confidentialite">Confidentialité</a></p>
</form>
</div>
<div id="offre-merci" hidden>
<div class="merci">
<span class="merci__icone" aria-hidden="true"><svg width="26" height="26" viewBox="0 0 24 24" fill="none" stroke="#0B1B33" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12l5 5L20 7"></path></svg></span>
<p class="merci__titre" tabindex="-1">Merci, c'est noté !</p>
<p class="merci__texte">On vous rappelle sous 24 h ouvrées pour lancer votre site.</p>
</div>
</div>
</div>'''


def page_offre():
    url = f'{DOMAINE}/{OFFRE_SLUG}'
    titre = 'Site internet à 299 € TTC à Caen, sans abonnement | TS Impact'
    description = 'Votre site internet à 299 € TTC à Caen : sans frais cachés, sans abonnement, satisfait ou remboursé 14 jours, en ligne 48 h après réception de vos contenus.'
    ariane = [('Accueil', '/'), ('Site internet à 299 €', f'/{OFFRE_SLUG}')]
    jsonld = {
        '@context': 'https://schema.org',
        '@graph': [
            {
                '@type': 'Service',
                '@id': url + '#service',
                'name': 'Site internet à 299 € TTC',
                'serviceType': 'Création de site internet',
                'description': description,
                'url': url,
                'provider': {'@id': DOMAINE + '/#entreprise'},
                'areaServed': [
                    {'@type': 'City', 'name': 'Caen'},
                    {'@type': 'AdministrativeArea', 'name': 'Calvados'},
                    {'@type': 'AdministrativeArea', 'name': 'Normandie'},
                ],
                'offers': {
                    '@type': 'Offer', 'url': url, 'price': 299, 'priceCurrency': 'EUR',
                    'priceSpecification': {'@type': 'PriceSpecification', 'price': 299, 'priceCurrency': 'EUR', 'valueAddedTaxIncluded': True},
                },
            },
            {
                '@type': 'FAQPage',
                '@id': url + '#faq',
                'mainEntity': [
                    {'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': r}}
                    for q, r in OFFRE_FAQ
                ],
            },
            breadcrumb_ld(ariane),
        ],
    }
    garanties = '\n'.join(
        f'<li class="garantie"><span class="garantie__icone" aria-hidden="true"><svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12l5 5L20 7"></path></svg></span><h3 class="garantie__titre">{e(t)}</h3><p class="garantie__texte">{e(x)}</p></li>'
        for t, x in OFFRE_GARANTIES
    )
    compris = '\n'.join(f'<li>{COCHE}<span>{e(x)}</span></li>' for x in OFFRE_COMPRIS)
    faq = '\n'.join(
        f'<div class="question">\n<h3 class="question__titre">{e(q)}</h3>\n<p class="question__reponse">{e(r)}</p>\n</div>'
        for q, r in OFFRE_FAQ
    )
    atouts = ''.join(f'<li>{COCHE}{t}</li>' for t, _ in OFFRE_GARANTIES)
    entete = tete(titre, description, url, 'website', jsonld).replace('href="/#contact" class="btn btn--accent btn--petit"', 'href="#contact" class="btn btn--accent btn--petit"')
    return entete + f'''
<main id="contenu">
<section class="hero section-marine fonce" aria-labelledby="titre-offre">
<div class="hero__grille">
<div class="hero__texte">
<p class="pastille"><span class="pastille__point" aria-hidden="true"></span>Offre TS Impact · Caen et Calvados</p>
<h1 id="titre-offre" class="hero__titre">Votre site internet à <span class="jaune">299&nbsp;€&nbsp;TTC.</span> Point.</h1>
<p class="hero__intro">Un site vitrine professionnel jusqu'à 5 pages, payé une seule fois. Pas d'abonnement, pas de frais cachés, et si vous n'êtes pas satisfait, vous êtes remboursé.</p>
<ul class="atouts atouts--colonne">{atouts}</ul>
</div>
{formulaire_offre()}
</div>
</section>

<section class="section-blanche" aria-labelledby="titre-garanties">
<div class="conteneur">
<div class="intro-section">
<p class="surtitre">Nos 4 engagements</p>
<h2 id="titre-garanties" class="titre-section">Ce que vous voyez est ce que vous payez.</h2>
</div>
<ul class="garanties">
{garanties}
</ul>
</div>
</section>

<section class="section-grise" aria-labelledby="titre-compris">
<div class="conteneur offre-detail">
<div class="intro-section">
<p class="surtitre">Ce qui est compris</p>
<h2 id="titre-compris" class="titre-section">Tout ça pour 299&nbsp;€&nbsp;TTC, une seule fois.</h2>
<p class="texte-section">Pas d'options à ajouter, pas de mauvaise surprise sur la facture.</p>
</div>
<div class="offre-detail__cartes">
<div class="carte-blanche">
<ul class="liste-coches liste-coches--grande">
{compris}
</ul>
</div>
<div class="carte-blanche carte-blanche--note">
<h3 class="carte-blanche__titre">Ce qui n'est pas compris, en toute transparence</h3>
<p>Votre <strong>nom de domaine</strong> (votre adresse, par exemple <em>votre-entreprise.fr</em>) et votre <strong>hébergement</strong> sont à votre nom et payés directement par vous, jamais par notre intermédiaire. On vous aide à les choisir et on vous indique leur coût <strong>avant de commencer</strong>. Il existe des hébergements gratuits pour un site vitrine.</p>
</div>
</div>
</div>
</section>

<section class="section-blanche" aria-labelledby="titre-etapes">
<div class="conteneur methode">
<div class="intro-section">
<p class="surtitre">Comment ça se passe</p>
<h2 id="titre-etapes" class="titre-section">Votre site en ligne en 4 étapes simples.</h2>
</div>
<ol class="etapes">
<li class="etape"><span class="etape__num">1</span><h3 class="etape__titre">On s'appelle</h3><p class="etape__texte">Vous remplissez le formulaire, on vous rappelle sous 24 h ouvrées pour comprendre votre activité.</p></li>
<li class="etape"><span class="etape__num">2</span><h3 class="etape__titre">Vous envoyez vos contenus</h3><p class="etape__texte">Textes, photos, logo. Pas de textes ? On les rédige avec vous.</p></li>
<li class="etape"><span class="etape__num">3</span><h3 class="etape__titre">En ligne en 48 h</h3><p class="etape__texte">Votre site est en ligne 48 h après réception de vos contenus, avec la prise en main expliquée.</p></li>
<li class="etape"><span class="etape__num">4</span><h3 class="etape__titre">14 jours pour être sûr</h3><p class="etape__texte">Pas satisfait dans les 14 jours après la mise en ligne ? On vous rembourse les 299 €.</p></li>
</ol>
</div>
</section>

<section class="section-grise" aria-labelledby="titre-faq-offre">
<div class="conteneur faq">
<h2 id="titre-faq-offre" class="titre-section">Vos questions, nos réponses franches.</h2>
<div class="faq__grille">
{faq}
</div>
</div>
</section>

<section class="section-accent" aria-labelledby="titre-fin-offre">
<div class="conteneur conteneur--88 fin-offre">
<h2 id="titre-fin-offre" class="titre-grand">Votre site à 299&nbsp;€, en ligne en 48&nbsp;h.</h2>
<p class="fin-offre__texte">Sans frais cachés · Sans abonnement · Satisfait ou remboursé 14 jours</p>
<div class="boutons">
<a href="#contact" class="btn btn--marine btn--grand">Je veux mon site à 299 €</a>
<a href="tel:+33613026045" class="btn btn--contour-marine">Appeler le 06 13 02 60 45</a>
</div>
</div>
</section>
</main>
<script src="/script.js" defer></script>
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
    urls = [('/', '2026-12-09'), ('/articles/', max(a['date'] for a in ARTICLES))]
    urls += [(f"/articles/{a['slug']}", a['date']) for a in ARTICLES]
    urls += [(f"/services/{s['slug']}", '2026-12-09') for s in SERVICES]
    urls += [(f'/{OFFRE_SLUG}', '2026-12-09')]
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

    dossier_services = SITE / 'services'
    dossier_services.mkdir(exist_ok=True)
    for s in SERVICES:
        (dossier_services / f"{s['slug']}.html").write_text(page_service(s), encoding='utf-8')

    accueil = SITE / 'index.html'
    contenu = accueil.read_text(encoding='utf-8')
    motif = re.compile(r'<!-- ARTICLES:DEBUT.*?<!-- ARTICLES:FIN -->', re.S)
    if not motif.search(contenu):
        raise SystemExit('Marqueurs ARTICLES introuvables dans site/index.html')
    accueil.write_text(motif.sub(lambda _: bloc_accueil(), contenu), encoding='utf-8')

    (SITE / f'{OFFRE_SLUG}.html').write_text(page_offre(), encoding='utf-8')
    (SITE / 'sitemap.xml').write_text(sitemap(), encoding='utf-8')
    print(f'{len(ARTICLES)} articles et {len(SERVICES)} pages services générés.')


if __name__ == '__main__':
    main()
