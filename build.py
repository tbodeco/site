"""Assemble le site TBO Déco.

Chaque page du dossier pages/ ne contient que son contenu propre.
Ce script lui ajoute l'en-tête (menu) et le pied de page communs,
copie les fichiers de static/ (styles, script, photos)
et écrit le site complet dans public/, le dossier mis en ligne.

Usage : python3 build.py
"""
import pathlib, shutil, time

ROOT = pathlib.Path(__file__).parent
PAGES_DIR = ROOT / "pages"
STATIC_DIR = ROOT / "static"
OUT = ROOT / "public"

# Numéro de version ajouté aux liens CSS et JS : force les navigateurs
# à recharger les styles et le script après chaque mise à jour.
VER = time.strftime("%Y%m%d%H%M")

PAGES = {
    "index": ("Accueil", "TBO Déco — Peinture, rénovation et décoration intérieure"),
    "services": ("Services", "Services — TBO Déco"),
    "realisations": ("Réalisations", "Réalisations — TBO Déco"),
    "a-propos": ("À propos", "À propos — TBO Déco"),
    "contact": ("Contact", "Contact et devis — TBO Déco"),
}
NAV = [("index", "Accueil"), ("services", "Services"), ("realisations", "Réalisations"), ("a-propos", "À propos")]

DESC = ("TBO Déco, décoratrice d’intérieur et peintre en bâtiment dans le sud de la Seine-et-Marne : "
        "peinture, rénovation, aménagement intérieur, home staging et projets clés en main.")
SEARCH = ("Site vitrine d’une artisane décoratrice d’intérieur et peintre en bâtiment. "
          "On y découvre ses services de peinture, rénovation, aménagement et home staging, ses réalisations en photos et un formulaire de demande de devis. "
          "Esthétique sobre et chaleureuse : fond lin, vert sauge, titres serif italiques. Site de décoration intérieure, portfolio d’artisan.")


def head(slug):
    title = PAGES[slug][1]
    return f"""<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="claude:search" content="{SEARCH}">
<meta name="description" content="{DESC}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{DESC}">
<meta property="og:image" content="photos/vitrine-salle-de-bain.jpg">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,400;0,500;0,600;1,400;1,500;1,600&family=Manrope:wght@400;500;600;700&display=swap">
<link rel="stylesheet" href="css/style.css?v={VER}">
</head>
<body>
"""


def header(slug):
    links = "\n      ".join(
        f'<a href="{s}.html"{" aria-current=\"page\"" if s == slug else ""}>{label}</a>' for s, label in NAV)
    cur = ' aria-current="page"' if slug == "contact" else ""
    return f"""<header class="top">
  <div class="wrap">
    <a class="logo" href="index.html" aria-label="TBO Déco, retour à l’accueil"><span>TBODECO</span></a>
    <button class="burger" type="button" aria-expanded="false" aria-controls="nav" aria-label="Ouvrir le menu">☰</button>
    <nav id="nav" class="nav" aria-label="Navigation principale">
      {links}
      <a class="btn" href="contact.html"{cur}>Demander un devis</a>
    </nav>
  </div>
</header>
"""


FOOTER = """<footer class="foot">
  <div class="wrap">
    <div>
      <a class="logo" href="index.html" aria-label="TBO Déco, accueil"><span>TBODECO</span></a>
      <p>Peinture, rénovation et décoration intérieure, pour des maisons où l’on se sent bien.</p>
    </div>
    <div>
      <h4>Le site</h4>
      <ul>
        <li><a href="index.html">Accueil</a></li>
        <li><a href="services.html">Services</a></li>
        <li><a href="realisations.html">Réalisations</a></li>
        <li><a href="a-propos.html">À propos</a></li>
        <li><a href="contact.html">Contact</a></li>
      </ul>
    </div>
    <div>
      <h4>Services</h4>
      <ul>
        <li><a href="services.html#peinture">Peinture &amp; rénovation</a></li>
        <li><a href="services.html#amenagement">Aménagement &amp; décoration</a></li>
        <li><a href="services.html#home-staging">Home staging</a></li>
        <li><a href="services.html#cle-en-main">Projet clé en main</a></li>
      </ul>
    </div>
    <div>
      <h4>Contact</h4>
      <ul>
        <li><a href="tel:+33631067338">06 31 06 73 38</a></li>
        <li><a href="mailto:tbodeco@gmail.com">tbodeco@gmail.com</a></li>
        <li>Sud Seine-et-Marne (77)</li>
        <li><a href="https://www.instagram.com/tbodeco/">Instagram @tbodeco</a></li>
      </ul>
    </div>
    <div class="legal">
      <span>© <span id="year">2026</span> TBO Déco · Tatiana Barlatier</span>
      <span>Photos : chantiers et réalisations TBO Déco</span>
    </div>
  </div>
</footer>
<script src="js/main.js?v=""" + VER + """"></script>
"""


def build():
    if OUT.exists():
        shutil.rmtree(OUT)
    shutil.copytree(STATIC_DIR, OUT)
    for slug in PAGES:
        body = (PAGES_DIR / f"{slug}.html").read_text(encoding="utf-8")
        html = head(slug) + header(slug) + "<main>\n" + body.strip() + "\n</main>\n" + FOOTER + "</body>\n</html>\n"
        (OUT / f"{slug}.html").write_text(html, encoding="utf-8")
    print(f"Site assemblé dans {OUT.name}/ ({len(PAGES)} pages).")


if __name__ == "__main__":
    build()
