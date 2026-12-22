# Site TBO Déco

Site vitrine de TBO Déco, Tatiana Barlatier : peinture, rénovation et décoration intérieure.
5 pages : Accueil, Services, Réalisations, À propos, Contact.

## Comment le site est rangé

| Dossier ou fichier | Ce qu'il contient |
| --- | --- |
| `pages/` | Le contenu de chaque page en français (textes, photos utilisées). **C'est ici qu'on modifie les textes.** |
| `pages/en/` | Les mêmes pages en anglais, avec les mêmes noms de fichiers. |
| `static/photos/` | Les photos du site (format JPEG, 1200 × 1600 px environ). |
| `static/css/style.css` | Les couleurs, les polices et la mise en page. |
| `static/js/main.js` | Le menu mobile, les filtres de la galerie, les curseurs avant / après, le formulaire de contact. |
| `build.py` | Assemble le site : ajoute à chaque page le menu et le pied de page communs, puis écrit le tout dans `public/`. |
| `netlify.toml` | Dit à Netlify de lancer `build.py` et de mettre en ligne `public/`. |

Le menu et le pied de page (téléphone, e-mail, liens) sont écrits **une seule fois**, dans `build.py`.
Ne modifie pas les fichiers de `public/` : ils sont recréés à chaque mise à jour.

## Mise en ligne

1. Le code est sur GitHub (compte de TBO Déco).
2. Netlify est relié au dépôt GitHub : à chaque modification enregistrée sur GitHub, Netlify reconstruit le site et le met en ligne tout seul, en moins d'une minute.

## Faire une modification

### Le plus simple : demander à Claude

Sur https://claude.ai/code, ouvrir le dépôt GitHub du site et demander en français, par exemple :

- « Sur la page Services, remplace la phrase sur le home staging par … »
- « Ajoute cette photo à la galerie Réalisations, catégorie Peinture. »
- « Ajoute un nouvel avant / après avec ces deux photos. »

Claude fait la modification et l'enregistre sur GitHub, puis Netlify met le site à jour.

### Directement sur GitHub

- **Changer un texte** : ouvrir le fichier de la page dans `pages/`, cliquer sur le crayon, modifier le texte entre les balises (sans toucher à ce qui est entre `<` et `>`), puis « Commit changes ».
- **Version anglaise** : chaque changement de texte, de photo ou de galerie se fait deux fois, dans `pages/` et dans `pages/en/`. Le picto langue de l'en-tête (globe + EN/FR) mène à la même page dans l'autre langue.
- **Ajouter une photo** : dans `static/photos/`, « Add file » puis « Upload files ». Nommer la photo en minuscules, sans espace ni accent (ex. `salon-vert.jpg`), puis l'ajouter dans la page voulue.
- **Remplacer une photo** : de préférence, lui donner un **nouveau nom**. Sinon, certains visiteurs peuvent encore voir l'ancienne pendant un jour.

## Où se trouve quoi

- **Galerie Réalisations** : `pages/realisations.html`. Chaque photo est une ligne `<button … data-cat="…">`. La catégorie (`deco`, `peinture` ou `renovation`) range la photo sous le bon onglet. La légende entre `<span>` et `</span>` ne cite que les savoir-faire, sans couleurs. Ajouter la même ligne, traduite, dans `pages/en/realisations.html`.
- **Curseurs avant / après** : dans `static/js/main.js`, liste `PROJETS` : nom des photos, titre et savoir-faire en français, puis en anglais.
- **Curseurs avant / après** (onglet Avant / après de Réalisations) : liste `PROJETS` au début de la partie « Avant / après » de `static/js/main.js`. Chaque projet utilise deux photos nommées `nom-avant.jpg` et `nom-apres.jpg`, au format vertical.
- **Téléphone, e-mail, zone, Instagram** : dans `build.py`, partie `T` (textes communs en français et en anglais), ainsi que dans `pages/contact.html` et `pages/en/contact.html`.

## Voir le site sur un ordinateur (facultatif)

Il faut Python 3.

```bash
python3 build.py
python3 -m http.server 8765 --directory public
```

Ouvrir ensuite http://localhost:8765 dans le navigateur.

## Choix de style

- Couleurs : lin `#F3EEE6`, vert sauge `#7E8B73`, vert profond `#3E4A3D`, greige `#C9BBA7`, encre `#1F1F1D`.
- Polices : Cormorant Garamond pour les grands titres, Manrope pour le texte. Les petits titres (étapes, chiffres, dates) sont en capitales espacées, sans italique.
- Le site reste toujours en thème clair, même quand le téléphone est en mode sombre.

## Reste à faire avant la mise en ligne

- [ ] Page **mentions légales** (obligatoire) : raison sociale, SIRET, adresse de l'entreprise, hébergeur (Netlify).
- [ ] Formulaire de contact : passer à Netlify Forms pour recevoir les demandes directement par e-mail.
- [ ] Polices hébergées dans le site plutôt que chargées depuis Google (RGPD).
- [ ] Une fois le nom de domaine choisi, mettre l'adresse complète dans `og:image` (`build.py`), pour l'aperçu des liens partagés.
