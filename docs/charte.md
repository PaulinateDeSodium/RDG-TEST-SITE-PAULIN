# Charte de développement des Ruches du Guiers

Ces treize règles s’appliquent à chaque intervention, de la conception à la reprise
du projet. Chaque contributeur examine leur pertinence avant de commencer et
rend compte des vérifications avant livraison. Un objectif chiffré doit être mesuré
avant d’être déclaré atteint.

## 1. Qualité et reprise du code

Organiser les fichiers par fonction, nommer clairement les composants et retirer
les essais inutilisés. Livrer par changements cohérents, testés et documentés.
Tenir le [guide de reprise](../README.md) à jour avec les commandes et décisions
nécessaires pour travailler sans dépendre de l’historique des conversations.

## 2. Conformité juridique

Appliquer le [guide de conformité](conformite.md) pendant le développement et avant
chaque livraison. Vérifier les sources officielles, demander les faits manquants,
préparer les documents et transmettre les preuves sans exposer de données privées.
Vérifier en particulier l’identité du prestataire, les droits des personnes et les
traceurs. Garder les fonctions concernées désactivées en cas de doute. Toute obligation
applicable non vérifiée bloque la validation finale. Aucune veille planifiée.

## 3. Sécurité proportionnée

Suivre le [guide de sécurité](securite.md). Limiter les permissions, protéger les
secrets, maintenir les dépendances et tester la reprise. Avant toute commande réelle,
tester côté serveur les quotas, doublons, autorisations, prix et quantités.
Conserver des protections simples à maintenir et vérifier leur efficacité.

## 4. Maîtrise des coûts

Privilégier les offres gratuites fiables. Avant de choisir un service, documenter
ses quotas, ses coûts récurrents, les dépassements et l’effet d’une hausse de trafic.
Prévoir des plafonds ou alertes si disponibles. Obtenir un accord avant toute dépense.

## 5. Indépendance technologique

Conserver la maîtrise du code, des comptes et des données par le porteur du projet.
Vérifier les licences. Choisir des technologies courantes, documenter l’installation
sans Codex ni ChatGPT et prévoir la migration vers un autre prestataire. Prévoir et
tester un export complet des données dans des formats documentés.

## 6. Compatibilité et accessibilité

Concevoir d’abord pour les petits écrans. Tester les parcours sur iPhone, Android,
tablettes, Windows et macOS, avec Safari, Chrome, Firefox et Edge, y compris en
connexion lente. Distinguer émulation et appareils réels. Viser WCAG 2.2 AA et
contrôler au clavier, au zoom et avec un lecteur d’écran les parcours essentiels.

## 7. Performances

Optimiser médias, animations, polices et dépendances. Viser au 75e percentile
des visites, sur mobile et ordinateur séparément, LCP ≤ 2,5 s, INP ≤ 200 ms
et CLS ≤ 0,1. Viser sur Lighthouse au moins 90/100 en performance et 95/100
en accessibilité. Consigner page, conditions et résultats. Distinguer mesures
de laboratoire et données réelles disponibles dans le respect de la règle 2.

## 8. Référencement

Conserver la directive `noindex` sur chaque page de préproduction et la vérifier
après publication. Elle ne protège aucune donnée confidentielle. Préparer pour
la production les URL lisibles, titres et descriptions propres à chaque page,
images optimisées, référencement local, données structurées vérifiables, plan
de site et règles d’exploration. Contrôler leur portée avant toute bascule.

## 9. Sauvegardes et réversibilité

Documenter le retour à une version saine dans Git. Avant de stocker des données
ou médias uniques, organiser des sauvegardes automatiques distinctes et protégées,
avec durées de conservation, procédure de restauration et essais datés.
Obtenir un accord avant toute suppression irréversible de données importantes.

## 10. Tests et contrôle qualité

Pour chaque fonction, tester le parcours nominal, les erreurs, les cas limites
et les régressions. Combiner tests automatisés, essais fonctionnels et contrôle
visuel mobile et ordinateur. Signaler les limites et les tests non effectués.
Le contrôle GitHub Actions `preview` couvre seulement les vérifications programmées.

## 11. Cohérence graphique et expérience utilisateur

La cohérence de l’ensemble du site est un critère obligatoire de validation.
Suivre le [guide visuel](direction-artistique.md) sur tous les écrans, y compris
les états d’attente, de confirmation et d’erreur. Corriger les écarts avant de
valider une maquette ou une évolution.

Construire progressivement une bibliothèque de composants réutilisables.
Centraliser couleurs, typographies, espacements, boutons, formulaires, icônes et
animations. Harmoniser les états de chargement, erreur, succès et focus. Vérifier
les composants dans leurs différents états avant de les généraliser.

Adopter un ton sobre et concret. Écrire des phrases courtes et aérer les
paragraphes. Faire sentir les valeurs à travers des gestes et des pratiques
vérifiables. Écarter les longs blocs de texte, les slogans génériques d’IA,
les icônes censées résumer les valeurs et toute allégation sans preuve.

## 12. Autonomie et décisions réservées

Dans le dépôt de test, réaliser en autonomie les corrections, optimisations, tests,
mises à jour documentaires et modifications demandées de l’aperçu.
Obtenir la validation explicite du porteur du projet avant toute décision graphique
majeure, modification commerciale, dépense, suppression de données importantes,
mise en production ou création ou réactivation de tâche planifiée.
Toute intervention sur le projet du développeur officiel est interdite.

## 13. Séparation des environnements

Limiter le travail à `PaulinateDeSodium/RDG-TEST-SITE-PAULIN`. Développer localement
sur une branche dédiée et publier la préproduction à l’[adresse unique de test](https://paulinatedesodium.github.io/RDG-TEST-SITE-PAULIN/).
Séparer accès, clés, données et services de chaque environnement. Utiliser des
données fictives et des services simulés. Aucun essai ne doit créer de commande,
paiement ou facture réelle, ni envoyer de message à un client.

Le domaine `lesruchesduguiers.fr` est signalé chez OVHcloud pour l’avenir.
L’offre d’hébergement reste à confirmer. Maintenir le domaine hors de l’aperçu.
Ne modifier ni DNS, ni messagerie, ni hébergement existant.
