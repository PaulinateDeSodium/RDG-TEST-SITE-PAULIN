const test = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const vm = require('node:vm');

function fixture() {
  const requests = [];
  class Image {
    set src(url) {
      this.url = url;
      this.naturalWidth = Number(url.split('/')[2]);
    }
    get src() { return this.url; }
    decode() {
      return new Promise((resolve, reject) => requests.push({url: this.src, resolve, reject}));
    }
  }
  const events = {}, watched = new Set();
  const context = {
    Image, window: { devicePixelRatio: 2 },
    document: { querySelector: () => null },
    IntersectionObserver: class {
      constructor(fn) { events.intersect = fn; }
      observe() {}
      unobserve() {}
    },
    ResizeObserver: class {
      constructor(fn) { events.resize = fn; }
      observe(img) { watched.add(img); }
      unobserve(img) { watched.delete(img); }
    },
    MutationObserver: class {
      constructor(fn) { events.mutate = fn; }
      observe() {}
    },
  };
  vm.runInNewContext(fs.readFileSync('assets/js/pots.js', 'utf8'), context);
  const api = context.createJarRenderer({'vanille-250': 'miniature'});
  const element = () => ({
    dataset: { jar: 'vanille-250', role: 'fiche' }, src: 'miniature',
    naturalWidth: 90, clientWidth: 200, isConnected: true,
  });
  return { requests, api, element, events, watched, context };
}

test('La miniature est disponible sans requête et le transfert est partagé', async () => {
  const { requests, api, element } = fixture();
  assert.match(api.markup('vanille-250', '250', 'fiche'), /src="miniature"/);
  assert.throws(() => api.markup('inconnu', '250', 'fiche'));
  const a = element(), b = element();
  const ready = Promise.all([api.upgrade(a), api.upgrade(b)]);
  assert.equal(requests.length, 1);
  assert.equal(a.src, 'miniature');
  requests[0].resolve();
  await ready;
  assert.equal(a.src, 'illustrations/legers/480/vanille-250.webp');
  assert.equal(a.src, b.src);
  await api.upgrade(element());
  assert.equal(requests.length, 1);
});

test('Les deux échecs conservent le visuel et autorisent une nouvelle tentative', async () => {
  const { requests, api, element } = fixture();
  const img = element();
  const ready = api.upgrade(img);
  requests[0].reject(new Error('hors ligne'));
  await new Promise(setImmediate);
  assert.equal(requests[1].url, 'illustrations/legers/216/vanille-250.webp');
  requests[1].reject(new Error('hors ligne'));
  await ready;
  assert.equal(img.src, 'miniature');
  const retry = api.upgrade(img);
  requests[2].resolve();
  await retry;
  assert.equal(img.src, requests[2].url);
});

test('Une réponse tardive respecte le format actuel et les éléments retirés', async () => {
  const { requests, api, element } = fixture();
  const a = element(), b = element();
  const ready = Promise.all([api.upgrade(a), api.upgrade(b)]);
  a.dataset.jar = 'vanille-500';
  b.isConnected = false;
  requests[0].resolve();
  await ready;
  assert.equal(a.src, 'miniature');
  assert.equal(b.src, 'miniature');
});

test('Les petits pots utilisent le plus petit fichier suffisant à densité double', async () => {
  for (const [css, width] of [[70, 144], [100, 216], [136, 288], [180, 360],
                              [220, 480], [320, 648], [490, 864]]) {
    const { requests, api, element } = fixture();
    const img = element();
    img.clientWidth = css;
    const ready = api.upgrade(img);
    assert.equal(requests[0].url, 'illustrations/legers/' + width + '/vanille-250.webp');
    requests[0].resolve();
    await ready;
  }
});

test('La rotation améliore les pots proches et conserve le meilleur fichier au retour', async () => {
  const { requests, events, watched, element } = fixture();
  const target = element();
  target.dataset.role = 'rayon';
  target.clientWidth = 72;
  events.intersect([{target, isIntersecting: true}]);
  assert.ok(watched.has(target));
  events.resize([{target}]);
  assert.equal(requests.length, 1);
  target.clientWidth = 135;
  events.resize([{target}]);
  assert.equal(requests.length, 2);
  requests[1].resolve();
  await new Promise(setImmediate);
  requests[0].resolve();
  await new Promise(setImmediate);
  target.clientWidth = 72;
  events.resize([{target}]);
  assert.equal(requests.length, 2);
  assert.equal(target.src, 'illustrations/legers/288/vanille-250.webp');
  events.intersect([{target, isIntersecting: false}]);
  assert.equal(watched.size, 0);
});

test('La fiche masquée attend sa mesure et se désabonne au retrait', () => {
  const { requests, events, watched, element } = fixture();
  const target = Object.assign(element(), {
    nodeType: 1, matches: () => true, querySelectorAll: () => [], clientWidth: 0,
  });
  events.mutate([{addedNodes: [target], removedNodes: []}]);
  assert.ok(watched.has(target));
  assert.equal(requests.length, 0);
  target.clientWidth = 260;
  events.resize([{target}]);
  assert.equal(requests[0].url, 'illustrations/legers/648/vanille-250.webp');
  events.mutate([{addedNodes: [], removedNodes: [target]}]);
  assert.equal(watched.size, 0);
  requests[0].resolve();
});

test('La scène en cours garde les fichiers pleine définition', async () => {
  const { requests, api, element, context } = fixture();
  context.document.querySelector = () => ({});
  const img = element();
  img.dataset.role = 'vedette';
  img.clientWidth = 65;
  const ready = api.upgrade(img);
  assert.equal(requests[0].url, 'illustrations/legers/864/vanille-250.webp');
  requests[0].resolve();
  await ready;
});
