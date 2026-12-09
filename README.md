# Site de TS Impact, agence web à Caen

Le site se trouve dans le dossier **`site/`**. C'est le seul dossier à mettre en ligne.
Les autres fichiers (`CLAUDE.md`, la maquette d'origine) servent au travail et ne sont pas publiés.

## Ouvrir le site sur votre ordinateur

1. Téléchargez le projet (sur GitHub : bouton vert **Code**, puis **Download ZIP**) et décompressez-le.
2. Ouvrez le dossier `site`.
3. Double-cliquez sur `index.html` : le site s'ouvre dans votre navigateur.

La page 404 ne s'affiche correctement qu'une fois le site en ligne (c'est normal).

## Contenu du dossier `site/`

| Fichier | Rôle |
|---|---|
| `index.html` | Page d'accueil (la maquette + bloc « Conseils ») |
| `articles/` | La liste des articles et les 6 articles |
| `services/` | Les 4 pages services (site, fiche Google, réseaux sociaux, Google Ads), chacune avec son formulaire de devis |
| `mentions-legales.html`, `confidentialite.html` | Pages légales |
| `404.html` | Page affichée quand une adresse n'existe pas |
| `styles.css` | Toute la mise en forme (couleur principale : `--accent: #FFC727`) |
| `script.js` | Fenêtre « Choisir cette offre » et envoi des formulaires |
| `fonts/` | Polices Bricolage Grotesque et Inter, hébergées sur le site |
| `_headers` | Règles de sécurité appliquées par Cloudflare |
| `sitemap.xml`, `robots.txt` | Pour Google |
| `favicon.*`, `apple-touch-icon.png`, `og-image.png` | Icônes et image de partage |

## Articles

Les textes des articles sont dans `outils/articles/` (un fichier par article) et la liste des articles
(titres, descriptions, catégories) est en haut de `outils/generer-articles.py`.
Les textes des pages services sont dans `outils/services/`, et leurs titres, prix et questions
fréquentes dans la liste `SERVICES` du même programme.
Après une modification, lancer depuis le dossier du projet :

```
python3 outils/generer-articles.py
```

Le programme refait les pages de `site/articles/` et de `site/services/`, le bloc « Conseils » de l'accueil et `site/sitemap.xml`.

## Activer les formulaires

Ouvrez `site/script.js` et collez votre clé Web3Forms entre les guillemets, tout en haut :

```js
var WEB3FORMS_ACCESS_KEY = 'votre-clé-ici';
```

Tant que la clé est vide, les formulaires affichent : « Le formulaire n'est pas encore activé. Appelez-nous au 06 13 02 60 45. »

## Informations encore à compléter

- Mentions légales : téléphone de Cloudflare (à vérifier) ; remplacer le SIREN par le SIRET définitif dès réception.
- Confidentialité : garanties des transferts hors Union européenne.
- Domaine `https://tsimpact.fr` acheté chez OVHcloud ; à relier à Cloudflare Pages lors de la mise en ligne.
