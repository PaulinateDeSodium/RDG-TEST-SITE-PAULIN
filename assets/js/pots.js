// Les aperçus proviennent exclusivement de la compilation privée.
// Chaque élément garde le bon visuel pendant le transfert du fichier détaillé.
function createJarRenderer(previews) {
  const selector = 'img[data-jar]';
  const widths = [144, 216, 288, 360, 480, 648, 864];
  const pending = new Map();
  const best = new Map();

  function markup(name, format, view) {
    if (!Object.hasOwn(previews, name) || !/^[a-z0-9-]+$/.test(name) ||
        !['250', '500', '1000', 'mini'].includes(format)) {
      throw new Error('Pot ou format inconnu');
    }
    const role = ['vedette', 'fiche'].includes(view) ? view : 'rayon';
    return '<img class="pot" width="864" height="1200" alt="" decoding="sync"' +
      ' data-jar="' + name + '" data-format="' + format + '" data-role="' + role +
      '" src="' + previews[name] + '">';
  }

  function load(name, width, priority) {
    const cached = best.get(name);
    if (cached && cached.naturalWidth >= width) return Promise.resolve(cached);
    const url = 'illustrations/legers/' + width + '/' + name + '.webp';
    if (!pending.has(url)) {
      const image = new Image();
      image.fetchPriority = priority;
      image.src = url;
      const request = image.decode().then(() => {
        if (image.naturalWidth > (best.get(name)?.naturalWidth || 0)) best.set(name, image);
        return best.get(name);
      }).finally(() => pending.delete(url));
      pending.set(url, request);
    }
    return pending.get(url);
  }

  async function upgrade(img) {
    const { jar: name, role } = img.dataset;
    const opening = role === 'vedette' && document.querySelector('#piste.en-cours');
    const target = opening ? 864 : img.clientWidth * window.devicePixelRatio;
    if (!target) return;
    const width = widths.find(w => w >= target) || 864;
    const priority = opening || role === 'fiche' ? 'high' : 'auto';
    function show(image) {
      if (img.isConnected && img.dataset.jar === name && image.naturalWidth > img.naturalWidth) {
        img.src = image.src;
      }
    }
    const cached = best.get(name);
    if (cached) show(cached);
    try {
      show(await load(name, width, priority));
    } catch {
      // Un seul repli, jamais de téléchargement de l’original non optimisé.
      if (width > 216 && !cached && img.isConnected) {
        try { show(await load(name, 216, priority)); }
        catch { /* L’aperçu local reste visible, y compris hors connexion. */ }
      }
    }
  }

  // Suivre uniquement les pots proches, sans mesurer le catalogue à chaque défilement.
  const sizes = new ResizeObserver(entries => {
    for (const {target} of entries) {
      if (target.isConnected) upgrade(target);
    }
  });

  function watch(img) {
    sizes.observe(img);
    upgrade(img);
  }

  const observer = new IntersectionObserver(entries => {
    for (const {target, isIntersecting} of entries) {
      if (isIntersecting && target.isConnected) watch(target);
      else sizes.unobserve(target);
    }
  }, {rootMargin: '150px 0px'});

  function visit(node, added) {
    if (node.nodeType !== 1) return;
    function handle(img) {
      if (!added) {
        observer.unobserve(img);
        sizes.unobserve(img);
      } else if (img.dataset.role === 'fiche') watch(img);
      else observer.observe(img);
    }
    if (node.matches(selector)) handle(node);
    node.querySelectorAll(selector).forEach(handle);
  }

  // Les filtres, fiches, coffrets et tiroirs remplacent leurs propres sous-arbres.
  new MutationObserver(records => {
    for (const record of records) {
      record.removedNodes.forEach(node => visit(node, false));
      record.addedNodes.forEach(node => visit(node, true));
    }
  }).observe(document.body, {subtree: true, childList: true});

  return { markup, upgrade };
}
