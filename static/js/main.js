// TBO Déco — interactions communes (menu, apparitions, galerie, formulaire)
{
  // Menu mobile
  const burger = document.querySelector('.burger');
  const nav = document.getElementById('nav');
  if (burger && nav) {
    burger.addEventListener('click', () => {
      const open = nav.classList.toggle('open');
      burger.setAttribute('aria-expanded', open);
      burger.textContent = open ? '✕' : '☰';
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
    const PROJETS = [
      ['bibliotheque', 'Bibliothèque', 'Mise en peinture de mobilier'],
      ['terracotta', 'Mur d’accent', 'Peinture'],
      ['chambre', 'Chambre', 'Papier peint · Peinture'],
      ['cuisine', 'Cuisine', 'Papier peint · Peinture de mobilier'],
      ['escalier', 'Escalier', 'Rénovation d’escalier'],
      ['plafond', 'Plafond bois', 'Rénovation de plafond'],
      ['lambris', 'Plafond en lambris', 'Peinture de plafond'],
      ['salle-a-manger', 'Salle à manger', 'Peinture · Rénovation'],
    ];
    rail.innerHTML = PROJETS.map(([k, t, c]) => `
      <article>
        <div class="vba">
          <img src="photos/${k}-avant.jpg" alt="${t}, avant les travaux" width="1200" height="1600" loading="lazy">
          <img class="after" src="photos/${k}-apres.jpg" alt="${t}, après les travaux" width="1200" height="1600" loading="lazy">
          <span class="lbl l1">Avant</span><span class="lbl l2">Après</span>
          <div class="handle" aria-hidden="true"></div>
          <input type="range" min="0" max="100" value="50" aria-label="Comparer avant et après : ${t}">
        </div>
        <h3>${t}</h3>
        <p>${c}</p>
      </article>`).join('');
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
      const subject = `Demande de devis – ${v('projet')} – ${v('nom')}`;
      const body = [
        `Bonjour Tatiana,`,
        ``,
        v('message'),
        ``,
        `Type de projet : ${v('projet')}`,
        `Ville : ${v('ville') || '—'}`,
        `Nom : ${v('nom')}`,
        `Téléphone : ${v('tel') || '—'}`,
        `E-mail : ${v('email')}`,
      ].join('\n');
      const href = `mailto:tbodeco@gmail.com?subject=${encodeURIComponent(subject)}&body=${encodeURIComponent(body)}`;
      note.hidden = false;
      note.textContent = 'Votre messagerie devrait s’ouvrir avec votre demande déjà rédigée : il ne reste qu’à l’envoyer. Si rien ne s’ouvre, écrivez directement à tbodeco@gmail.com.';
      window.location.href = href;
    });
  }
}
