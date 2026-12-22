"""Assemble le site TBO Déco.

Chaque page du dossier pages/ ne contient que son contenu propre.
Ce script lui ajoute l'en-tête (menu) et le pied de page communs,
copie les fichiers de static/ (styles, script, photos)
et écrit le site complet dans public/, le dossier mis en ligne.

Version anglaise : les pages de pages/en/ sont écrites dans public/en/,
avec les mêmes noms de fichiers. Le picto langue de l'en-tête passe
d'une version à l'autre en restant sur la même page.

Usage : python3 build.py
"""
import pathlib, re, shutil, time

ROOT = pathlib.Path(__file__).parent
PAGES_DIR = ROOT / "pages"
STATIC_DIR = ROOT / "static"
OUT = ROOT / "public"

# Numéro de version ajouté aux liens CSS et JS : force les navigateurs
# à recharger les styles et le script après chaque mise à jour.
VER = time.strftime("%Y%m%d%H%M")

PAGES = ["index", "services", "realisations", "a-propos", "contact", "mentions-legales"]

# Adresse du site en ligne (image de partage, liens entre langues)
SITE = "https://tbodeco.com"

# Textes communs, par langue
T = {
    "fr": {
        "titles": {
            "index": "TBO Déco — Peinture, rénovation et décoration intérieure",
            "services": "Services — TBO Déco",
            "realisations": "Réalisations — TBO Déco",
            "a-propos": "À propos — TBO Déco",
            "contact": "Contact et devis — TBO Déco",
            "mentions-legales": "Mentions légales — TBO Déco",
        },
        "legal": "Mentions légales",
        "nav": [("index", "Accueil"), ("services", "Services"), ("realisations", "Réalisations"), ("a-propos", "À propos")],
        "contact_label": "Contact",
        "cta": "Demander un devis",
        "home_aria": "TBO Déco, retour à l’accueil",
        "menu_aria": "Ouvrir le menu",
        "nav_aria": "Navigation principale",
        "switch": ("EN", "en", "Read this page in English"),
        "desc": ("TBO Déco, décoratrice d’intérieur et peintre en bâtiment dans le sud de la Seine-et-Marne : "
                 "peinture, rénovation, aménagement intérieur, home staging et projets clés en main."),
        "tagline": "Peinture, rénovation et décoration intérieure, pour des maisons où l’on se sent bien.",
        "foot_site": "Le site",
        "foot_services": "Services",
        "services": [("peinture", "Peinture &amp; rénovation"), ("amenagement", "Aménagement &amp; décoration"),
                     ("home-staging", "Home staging"), ("cle-en-main", "Projet clé en main")],
        "phone": "06 31 06 73 38",
        "zone": "Sud Seine-et-Marne (77)",
        "photos": "Photos : chantiers et réalisations TBO Déco",
    },
    "en": {
        "titles": {
            "index": "TBO Déco — Painting, renovation and interior design",
            "services": "Services — TBO Déco",
            "realisations": "Our work — TBO Déco",
            "a-propos": "About — TBO Déco",
            "contact": "Contact and quotes — TBO Déco",
            "mentions-legales": "Legal notice — TBO Déco",
        },
        "legal": "Legal notice",
        "nav": [("index", "Home"), ("services", "Services"), ("realisations", "Our work"), ("a-propos", "About")],
        "contact_label": "Contact",
        "cta": "Get a quote",
        "home_aria": "TBO Déco, back to home",
        "menu_aria": "Open the menu",
        "nav_aria": "Main navigation",
        "switch": ("FR", "fr", "Lire cette page en français"),
        "desc": ("TBO Déco, interior designer and painter-decorator based in France and working in Australia: "
                 "painting, renovation, interior styling, home staging and turnkey projects."),
        "tagline": "Painting, renovation and interior design, for homes that feel good to live in.",
        "foot_site": "The site",
        "foot_services": "Services",
        "services": [("peinture", "Painting &amp; renovation"), ("amenagement", "Interior design &amp; styling"),
                     ("home-staging", "Home staging"), ("cle-en-main", "Turnkey projects")],
        "phone": "+33 6 31 06 73 38",
        "zone": "France &amp; Australia",
        "photos": "Photos: TBO Déco projects and job sites",
    },
}

SEARCH = ("Site vitrine d’une artisane décoratrice d’intérieur et peintre en bâtiment, en français et en anglais. "
          "On y découvre ses services de peinture, rénovation, aménagement et home staging, ses réalisations en photos et un formulaire de demande de devis. "
          "Esthétique sobre et chaleureuse : fond lin, vert sauge, titres serif italiques. Site de décoration intérieure, portfolio d’artisan.")

GLOBE = ('<svg viewBox="0 0 24 24" width="17" height="17" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="1.6">'
         '<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c2.6 2.6 3.9 5.6 3.9 9s-1.3 6.4-3.9 9c-2.6-2.6-3.9-5.6-3.9-9S9.4 5.6 12 3z"/></svg>')


def root(lang):
    """Chemin vers la racine du site depuis une page de cette langue."""
    return "../" if lang == "en" else ""


def other_url(lang, slug):
    return f"en/{slug}.html" if lang == "fr" else f"../{slug}.html"


def head(lang, slug):
    t = T[lang]; r = root(lang); title = t["titles"][slug]
    page = "" if slug == "index" else f"{slug}.html"
    fr_url = f"{SITE}/{page}"
    en_url = f"{SITE}/en/{page}"
    return f"""<!DOCTYPE html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="claude:search" content="{SEARCH}">
<meta name="description" content="{t['desc']}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{t['desc']}">
<meta property="og:url" content="{fr_url if lang == 'fr' else en_url}">
<meta property="og:image" content="{SITE}/photos/vitrine-salle-de-bain.jpg">
<link rel="alternate" hreflang="fr" href="{fr_url}">
<link rel="alternate" hreflang="en" href="{en_url}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,400;0,500;0,600;1,400;1,500;1,600&family=Manrope:wght@400;500;600;700&display=swap">
<link rel="stylesheet" href="{r}css/style.css?v={VER}">
</head>
<body>
"""


def header(lang, slug):
    t = T[lang]
    links = "\n      ".join(
        f'<a href="{s}.html"{" aria-current=\"page\"" if s == slug else ""}>{label}</a>' for s, label in t["nav"])
    cur = ' aria-current="page"' if slug == "contact" else ""
    code, hl, label = t["switch"]
    return f"""<header class="top">
  <div class="wrap">
    <a class="logo" href="index.html" aria-label="{t['home_aria']}"><span>TBODECO</span></a>
    <nav id="nav" class="nav" aria-label="{t['nav_aria']}">
      {links}
      <a class="btn" href="contact.html"{cur}>{t['cta']}</a>
    </nav>
    <a class="lang" href="{other_url(lang, slug)}" hreflang="{hl}" lang="{hl}" aria-label="{label}" title="{label}">{GLOBE}<span>{code}</span></a>
    <button class="burger" type="button" aria-expanded="false" aria-controls="nav" aria-label="{t['menu_aria']}">☰</button>
  </div>
</header>
"""


def footer(lang):
    t = T[lang]; r = root(lang)
    site = "\n        ".join(f'<li><a href="{s}.html">{label}</a></li>' for s, label in t["nav"] + [("contact", t["contact_label"])])
    serv = "\n        ".join(f'<li><a href="services.html#{a}">{label}</a></li>' for a, label in t["services"])
    return f"""<footer class="foot">
  <div class="wrap">
    <div>
      <a class="logo" href="index.html" aria-label="TBO Déco"><span>TBODECO</span></a>
      <p>{t['tagline']}</p>
    </div>
    <div>
      <h4>{t['foot_site']}</h4>
      <ul>
        {site}
      </ul>
    </div>
    <div>
      <h4>{t['foot_services']}</h4>
      <ul>
        {serv}
      </ul>
    </div>
    <div>
      <h4>Contact</h4>
      <ul>
        <li><a href="tel:+33631067338">{t['phone']}</a></li>
        <li><a href="mailto:tbodeco@gmail.com">tbodeco@gmail.com</a></li>
        <li>{t['zone']}</li>
        <li><a href="https://www.instagram.com/tbodeco/">Instagram @tbodeco</a></li>
      </ul>
    </div>
    <div class="legal">
      <span>© <span id="year">2026</span> TBO Déco · Tatiana Barlatier</span>
      <span>{t['photos']} · <a href="mentions-legales.html">{t['legal']}</a></span>
    </div>
  </div>
</footer>
<script src="{r}js/main.js?v={VER}"></script>
"""


def build():
    if OUT.exists():
        shutil.rmtree(OUT)
    shutil.copytree(STATIC_DIR, OUT)
    count = 0
    for lang, src, dst in (("fr", PAGES_DIR, OUT), ("en", PAGES_DIR / "en", OUT / "en")):
        dst.mkdir(exist_ok=True)
        for slug in PAGES:
            body = (src / f"{slug}.html").read_text(encoding="utf-8").strip()
            if lang == "en":
                # Les photos restent à la racine : on remonte d'un dossier.
                body = re.sub(r'(src|href)="(photos|images)/', r'\1="../\2/', body)
            html = head(lang, slug) + header(lang, slug) + "<main>\n" + body + "\n</main>\n" + footer(lang) + "</body>\n</html>\n"
            (dst / f"{slug}.html").write_text(html, encoding="utf-8")
            count += 1
    print(f"Site assemblé dans {OUT.name}/ ({count} pages, français et anglais).")


if __name__ == "__main__":
    build()
