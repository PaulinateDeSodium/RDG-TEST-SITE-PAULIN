# Règles de travail RDG

Ces règles couvrent tout le dépôt. Chaque agent doit les lire avant de commencer.
Lire la [feuille de route](docs/feuille-de-route.md) à chaque reprise. Revenir à la
phase active après tout détour. Tenir à jour le point de reprise et les validations.

Lire et appliquer la [charte des 13 règles](docs/charte.md) avant toute tâche.
Transmettre cette consigne à chaque agent délégué. Avant fusion, vérifier les
contributions ensemble et renseigner le modèle de pull request, y compris pour
les demandes créées en ligne de commande. Signaler les limites et accords manquants.

## Isoler le projet

- Travailler uniquement dans `PaulinateDeSodium/RDG-TEST-SITE-PAULIN`.
  Vérifier la racine avec `git rev-parse --show-toplevel`, les destinations avec
  `git remote -v` et les modifications locales avec `git status -sb`.
  En cas de destination différente, arrêter l’envoi.
- Ne jamais modifier le dépôt officiel, son déploiement, son domaine ou ses données.
  Utiliser des données fictives et des ressources autorisées à la publication.

## Déléguer et intégrer

Le pilote et les agents respectent la charte et la feuille de route à chaque
étape. Aucun n’accède à la production.

1. Le pilote déduit les missions du résultat attendu de la phase active. Il fixe
   des critères vérifiables pour chacune et la confie à un nouvel agent dédié
   avec le seul contexte nécessaire. Les agents en parallèle travaillent sur
   des fichiers distincts.
2. Chaque agent remet son travail, ses preuves, ses tests et leurs limites.
   Le pilote vérifie lui-même le résultat et les preuves au regard des critères.
   Pour chaque écart, il précise au même agent la correction attendue. L’agent
   corrige et le pilote reteste. Ils répètent ce cycle jusqu’à conformité sans
   relance du demandeur.
3. Le pilote seul réorganise et intègre les contributions, teste l’ensemble
   et publie l’aperçu. Il présente le résultat, les preuves et les limites au
   demandeur pour validation ou corrections. Toute correction suit le même
   cycle. Après accord explicite sur la phase, il poursuit la feuille de route.

Ne solliciter le demandeur que pour une information ou un accord indispensable,
ou pour un blocage persistant après essai des alternatives autorisées. Préciser
les essais et poursuivre les tâches indépendantes. Ce cycle ne crée ni ne
réactive de tâche planifiée.

## Respecter les obligations légales

- Auditer pendant le développement et avant chaque livraison. Consigner dans chaque
  pull request les impacts, vérifications et points ouverts, même si le changement
  est sans incidence sur le site. Ne pas réactiver de veille planifiée sans demande explicite.

- Appliquer le [guide de conformité](docs/conformite.md) dès la conception, y compris
  pour l’aperçu public. Vérifier les textes en vigueur et les flux réels à chaque évolution.
- Documenter les contrôles, décisions et écarts sans données personnelles dans Git.
  Garder désactivée toute fonction dont les obligations restent à résoudre. Signaler
  les lacunes existantes à l’éditeur et ne jamais inventer de mentions légales.
- Demander à l’éditeur les faits manquants dès qu’ils deviennent nécessaires. Rédiger
  les documents et réaliser les corrections possibles. À chaque livraison, transmettre
  les preuves et limites au demandeur. Appliquer la procédure de validation finale
  du guide et suspendre la validation pour tout point applicable non vérifié.

## Sécurité proportionnée

- Appliquer le [guide de sécurité](docs/securite.md) à chaque changement. Exécuter
  `python3 tests/test_security.py` avant envoi et vérifier les résultats GitHub Actions.
- Adapter les contrôles avec les fonctionnalités. Justifier et tester chaque ouverture
  de permission. Ne jamais activer une opération réelle sur la seule foi du navigateur.

## Organiser le code

- Choisir des noms explicites et une responsabilité claire par fichier.
  Créer les dossiers au premier besoin. Ranger les styles partagés dans `assets/css/`,
  les scripts dans `assets/js/` et les images optimisées dans `assets/images/`.
- Privilégier le HTML sémantique et les fonctions natives du navigateur.
  Justifier toute dépendance ajoutée et documenter son installation.
- Retirer les essais abandonnés, doublons, traces de débogage et fichiers inutilisés
  liés à la modification. Conserver les anciennes versions dans Git.
- Mettre à jour le README si la structure, les commandes, les tests ou la publication
  changent. Consigner les décisions techniques importantes et leur raison.

## Vérifier et livrer

1. Préserver les travaux en cours des autres contributeurs. Isoler les changements
   importants sur une branche courte et les relire avant intégration à `main`.
2. Pour toute évolution visuelle, vérifier sur mobile et ordinateur les débordements,
   la lisibilité, la navigation au clavier, les liens, les ressources et la console.
   Pour une correction fonctionnelle, reproduire le défaut puis vérifier le correctif.
   Exécuter les tests disponibles et signaler les contrôles impossibles.
3. Ajouter explicitement les fichiers voulus. Relire `git diff --cached` et lancer
   `git diff --cached --check`. Exclure les secrets, données privées et fichiers temporaires.
4. Enregistrer chaque changement cohérent dans un commit explicite en français.
   Vérifier la destination avant publication. Ne jamais forcer un envoi sur `main`.
5. Vérifier la synchronisation avec GitHub et le résultat publié à l’adresse unique
   du README. Indiquer ce qui a changé, les vérifications faites et les limites restantes.
