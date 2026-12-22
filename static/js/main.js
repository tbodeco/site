// TBO Déco — interactions communes (menu, apparitions, galerie, formulaire)
{
  // Langue de la page : les pages anglaises sont dans en/, les photos à la racine
  const EN = document.documentElement.lang === 'en';
  const ROOT = EN ? '../' : '';
  // Menu mobile
  const burger = document.querySelector('.burger');
  const nav = document.getElementById('nav');
  if (burger && nav) {
    burger.addEventListener('click', () => {
      const open = nav.classList.toggle('open');
      burger.setAttribute('aria-expanded', open);
      burger.textContent = open ? '✕' : '☰';
      burger.setAttribute('aria-label', open ? (EN ? 'Close the menu' : 'Fermer le menu') : (EN ? 'Open the menu' : 'Ouvrir le menu'));
    });
  }

  // Apparition douce au défilement
  const items = document.querySelectorAll('.reveal');
  if ('IntersectionObserver' in window) {
    const revealObs = new IntersectionObserver((entries) => {
      for (const e of entries) {
        if (e.isIntersecting) { e.target.classList.add('in'); revealObs.unobserve(e.target); }
      }
    }, { rootMargin: '0px 0px -8% 0px' });
    items.forEach((el) => revealObs.observe(el));
  } else {
    items.forEach((el) => el.classList.add('in'));
  }

  // Année du pied de page
  const year = document.getElementById('year');
  if (year) year.textContent = new Date().getFullYear();

  // Galerie : filtres
  const filters = document.querySelectorAll('.filters button');
  const tiles = document.querySelectorAll('.gallery button');
  filters.forEach((btn) => btn.addEventListener('click', () => {
    const cat = btn.dataset.cat;
    filters.forEach((b) => b.setAttribute('aria-pressed', b === btn));
    const ba = cat === 'avant-apres';
    tiles.forEach((t) => { t.hidden = cat !== 'tout' && t.dataset.cat !== cat; });
    const gal = document.querySelector('.gallery');
    const panel = document.getElementById('avant-apres');
    if (gal && panel) { gal.hidden = ba; panel.hidden = !ba; }
  }));
  if (location.hash === '#avant-apres') document.querySelector('.filters [data-cat="avant-apres"]')?.click();

  // Galerie : agrandissement
  const box = document.getElementById('lightbox');
  if (box && box.showModal) {
    const img = box.querySelector('img');
    const cap = box.querySelector('p');
    tiles.forEach((t) => t.addEventListener('click', () => {
      const src = t.querySelector('img');
      img.src = src.src;
      img.alt = src.alt;
      cap.textContent = t.querySelector('span')?.textContent || '';
      box.showModal();
    }));
    box.querySelector('.close').addEventListener('click', () => box.close());
    box.addEventListener('click', (e) => { if (e.target === box) box.close(); });
  }

  // Avant / après : curseurs verticaux, défilement deux par deux
  const rail = document.getElementById('rail');
  if (rail) {
    // [photos, titre, savoir-faire, titre anglais, savoir-faire anglais]
    const PROJETS = [
      ['bibliotheque', 'Bibliothèque', 'Mise en peinture de mobilier', 'Bookcase', 'Furniture painting'],
      ['terracotta', 'Mur d’accent', 'Peinture', 'Feature wall', 'Painting'],
      ['chambre', 'Chambre', 'Papier peint · Peinture', 'Bedroom', 'Wallpaper · Painting'],
      ['cuisine', 'Cuisine', 'Papier peint · Peinture de mobilier', 'Kitchen', 'Wallpaper · Furniture painting'],
      ['escalier', 'Escalier', 'Rénovation d’escalier', 'Staircase', 'Staircase renovation'],
      ['plafond', 'Plafond bois', 'Rénovation de plafond', 'Timber ceiling', 'Ceiling renovation'],
      ['lambris', 'Plafond en lambris', 'Peinture de plafond', 'Lined ceiling', 'Ceiling painting'],
      ['salle-a-manger', 'Salle à manger', 'Peinture · Rénovation', 'Dining room', 'Painting · Renovation'],
    ];
    const L = EN
      ? { before: 'Before', after: 'After', alt1: 'before the work', alt2: 'after the work', cmp: 'Compare before and after' }
      : { before: 'Avant', after: 'Après', alt1: 'avant les travaux', alt2: 'après les travaux', cmp: 'Comparer avant et après' };
    rail.innerHTML = PROJETS.map(([k, tFr, cFr, tEn, cEn]) => {
      const t = EN ? tEn : tFr;
      const c = EN ? cEn : cFr;
      return `
      <article>
        <div class="vba">
          <img src="${ROOT}photos/${k}-avant.jpg" alt="${t}, ${L.alt1}" width="1200" height="1600" loading="lazy">
          <img class="after" src="${ROOT}photos/${k}-apres.jpg" alt="${t}, ${L.alt2}" width="1200" height="1600" loading="lazy">
          <span class="lbl l1">${L.before}</span><span class="lbl l2">${L.after}</span>
          <div class="handle" aria-hidden="true"></div>
          <input type="range" min="0" max="100" value="50" aria-label="${L.cmp}${EN ? ': ' : ' : '}${t}">
        </div>
        <h3>${t}</h3>
        <p>${c}</p>
      </article>`;
    }).join('');
    rail.querySelectorAll('.vba').forEach((v) => {
      const r = v.querySelector('input');
      r.addEventListener('input', () => v.style.setProperty('--x', r.value + '%'));
    });
    const pas = () => {
      const art = rail.querySelector('article');
      const n = window.matchMedia('(max-width: 700px)').matches ? 1 : 2;
      return (art.getBoundingClientRect().width + 22) * n;
    };
    document.querySelectorAll('.rail-nav button').forEach((b) => b.addEventListener('click', () => {
      rail.scrollBy({ left: pas() * Number(b.dataset.dir), behavior: 'smooth' });
    }));
    rail.addEventListener('keydown', (e) => {
      if (e.target !== rail) return;
      if (e.key === 'ArrowRight') rail.scrollBy({ left: pas(), behavior: 'smooth' });
      if (e.key === 'ArrowLeft') rail.scrollBy({ left: -pas(), behavior: 'smooth' });
    });
  }

  // Formulaire de contact : prépare un e-mail dans la messagerie du visiteur
  const form = document.getElementById('devis');
  if (form) {
    const note = document.getElementById('form-note');
    form.addEventListener('submit', (e) => {
      e.preventDefault();
      if (!form.reportValidity()) return;
      const v = (id) => document.getElementById(id).value.trim();
      const subject = EN
        ? `Quote request – ${v('projet')} – ${v('nom')}`
        : `Demande de devis – ${v('projet')} – ${v('nom')}`;
      const body = (EN ? [
        `Hello Tatiana,`,
        ``,
        v('message'),
        ``,
        `Type of project: ${v('projet')}`,
        `Location: ${v('ville') || '—'}`,
        `Name: ${v('nom')}`,
        `Phone: ${v('tel') || '—'}`,
        `Email: ${v('email')}`,
      ] : [
        `Bonjour Tatiana,`,
        ``,
        v('message'),
        ``,
        `Type de projet : ${v('projet')}`,
        `Ville : ${v('ville') || '—'}`,
        `Nom : ${v('nom')}`,
        `Téléphone : ${v('tel') || '—'}`,
        `E-mail : ${v('email')}`,
      ]).join('\n');
      const href = `mailto:tbodeco@gmail.com?subject=${encodeURIComponent(subject)}&body=${encodeURIComponent(body)}`;
      note.hidden = false;
      note.textContent = EN
        ? 'Your email app should open with your request already written: all that’s left is to send it. If nothing opens, write directly to tbodeco@gmail.com.'
        : 'Votre messagerie devrait s’ouvrir avec votre demande déjà rédigée : il ne reste qu’à l’envoyer. Si rien ne s’ouvre, écrivez directement à tbodeco@gmail.com.';
      window.location.href = href;
    });
  }
}
