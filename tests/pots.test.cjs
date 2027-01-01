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
  const context = {
    Image, window: { devicePixelRatio: 2 },
    document: { querySelector: () => null },
    IntersectionObserver: class {},
    MutationObserver: class { observe() {} },
  };
  vm.runInNewContext(fs.readFileSync('assets/js/pots.js', 'utf8'), context);
  const api = context.createJarRenderer({'vanille-250': 'miniature'});
  const element = () => ({
    dataset: { jar: 'vanille-250', role: 'fiche' }, src: 'miniature',
    naturalWidth: 90, clientWidth: 200, isConnected: true,
  });
  return { requests, api, element };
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
  assert.equal(a.src, 'illustrations/legers/648/vanille-250.webp');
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
