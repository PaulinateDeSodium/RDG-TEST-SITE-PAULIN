# RDG-TEST-SITE-PAULIN

[Voir l’aperçu public](https://paulinatedesodium.github.io/RDG-TEST-SITE-PAULIN/)
[Phase en cours et journal des validations](docs/feuille-de-route.md)


Ce dépôt indépendant contient la maquette RDG. Seule la page d’attente est en place.
Le site officiel, ses données et son hébergement restent hors du périmètre.

## Reprendre le projet

Utiliser le serveur local pour que la politique de sécurité autorise les styles.
Pour tester les chemins comme sur GitHub Pages, lancer ces commandes avec Git et Python 3
depuis le dossier qui accueillera le projet.

```sh
git clone https://github.com/PaulinateDeSodium/RDG-TEST-SITE-PAULIN.git
cd RDG-TEST-SITE-PAULIN
python3 -m http.server 8000 --bind 127.0.0.1
```

Ouvrir [la copie locale](http://127.0.0.1:8000/) puis arrêter le serveur avec Ctrl+C.
La page est statique, sans compilation, dépendance externe ni clé d’accès.
Le HTML de `index.html` charge les styles de `assets/css/preview.css`.
Exécuter `python3 tests/test_security.py` depuis la racine avant chaque envoi.
Voir le [guide de sécurité](docs/securite.md) pour le périmètre et les limites.

## Garder les médias hors de GitHub

Conserver photos, vidéos et archives hors du dossier publié, y compris les versions
optimisées. Les dessins SVG en tracés seuls peuvent être suivis. Après clonage,
si aucun autre hook n’est installé, activer le contrôle local avant commit avec
`git config --local core.hooksPath .githooks`.

Après ajout des fichiers, lancer `python3 tests/test_security.py MediaGuard`.
Le contrôle examine les extensions, les signatures courantes et les données
intégrées dans les fichiers de l’index. Il ne couvre ni l’historique, ni tous
les encodages. GitHub Actions le rejoue après envoi, donc la vérification
locale est indispensable avant de partager une branche.

## Contribuer et publier

La [charte de développement](docs/charte.md) rassemble les 13 règles du projet.
Utiliser le [modèle de pull request](.github/pull_request_template.md) avant fusion.

Consulter le [guide de conformité et les points ouverts](docs/conformite.md) avant toute publication.

Lire les [règles communes aux développeurs et aux agents](AGENTS.md) avant toute modification.
Les réglages de formatage figurent dans `.editorconfig`. Git normalise le texte via
`.gitattributes` et ignore les fichiers locaux courants via `.gitignore`.

GitHub Pages publie automatiquement la racine de `main` à l’adresse d’aperçu.
Utiliser des chemins relatifs pour que les ressources fonctionnent sous
`/RDG-TEST-SITE-PAULIN/`. Tout fichier suivi est public, même sans lien depuis la page.

Après publication, vérifier le déploiement dans l’onglet Actions, puis ouvrir l’aperçu.
Pour annuler une modification publiée, identifier le commit avec `git log --oneline`,
créer un correctif avec `git revert <identifiant>`, le tester puis le publier.

### Visuels de la maquette privée 08.1

Le dépôt contient le chargeur et ses tests. La page publique reste inchangée.
Depuis la racine, le générateur privé importe `build` de `tools.prepare_pots`
(Python 3.9+, ImageMagick 7 avec WebP). Passer à `build` le chemin **hors Git**
du répertoire `illustrations/legers` servi par la maquette. Chaque sous-dossier
144, 216, 288, 360, 480, 648 et 864 doit contenir les 36 fichiers `référence-format.webp`
énumérés dans le module. Conserver les proportions 18:25 et la transparence.

Avant cet assemblage, appeler `prepare_sizes(originaux, directory)` du même
module avec le dossier des 36 PNG validés et celui des WebP. Les sources restent
hors du dépôt. Les tailles dépendent de la largeur affichée et de la densité de
l’écran. Les pots proches de la fenêtre suivent aussi les rotations.

Pour les autres illustrations, appeler `tools.prepare_illustrations.prepare(d)`
sur le dossier privé contenant `illustrations/{aquarelle,film}.webp` et
`naissance-v10/noir.png`. Les variantes sont produites dans `web/`.
Utiliser `responsive(nom, tailles_css)` pour les attributs des images.
Le logo animé conserve ses dimensions exactes en WebP sans perte.

Insérer le code retourné par `build` uniquement dans le script privé, après création de
`document.body` et avant le premier rendu. Utiliser `jarImages.markup(name, format, view)`
avec le nom sans extension, le format et la vue (rayon, fiche ou vedette).
Pour l’ouverture, attendre `jarImages.upgrade(img)` avant le dessin sur canvas.
Les aperçus 90 × 125 restent visibles en cas d’échec des versions détaillées.
Ne jamais versionner le script généré, qui contient ces aperçus.

Exécuter `node --test tests/pots.test.cjs` (Node 20+) et `python3 tests/test_security.py`.
Pour revenir en arrière, restaurer ensemble la version précédente du générateur
privé et celle du chargeur puis reconstruire la maquette.
