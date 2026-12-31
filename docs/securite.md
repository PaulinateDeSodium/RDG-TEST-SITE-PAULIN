# Sécurité des Ruches du Guiers

## Aperçu public

GitHub Pages héberge uniquement des fichiers publics. Garder les données clients,
secrets et traitements métier hors du dépôt et du navigateur. La page d’attente
autorise les styles de même origine et refuse par défaut les autres ressources,
les formulaires et les changements de base des URL. Elle ne transmet pas de référent.
Conserver la politique CSP avant toute ressource. Pour une évolution, ouvrir
uniquement les sources nécessaires et adapter les tests dans la même proposition.

Lancer `python3 tests/test_security.py` depuis la racine (Python 3 et Git).
La vérification repère une politique absente ou modifiée, certaines balises actives
et des noms de fichiers sensibles suivis. Elle ne détecte pas tous les secrets.
GitHub Actions la rejoue sur les envois et propositions avec accès en lecture.
La règle [Protection main RDG](https://github.com/PaulinateDeSodium/RDG-TEST-SITE-PAULIN/settings/rules/30987297)
interdit la suppression et les envois forcés sur la branche par défaut `main`.

Pour publier, créer une branche de travail puis ouvrir une pull request vers `main`.
Relire les changements et mettre la branche à jour si nécessaire. Attendre la réussite
du contrôle GitHub Actions `preview` avant la fusion. Aucune approbation externe
n’est requise. Après fusion, vérifier séparément le déploiement GitHub Pages.

## Accès et reprise

- Utiliser des comptes individuels avec double authentification, codes de secours
  conservés hors ligne et droits minimaux. Réviser régulièrement les accès et
  révoquer ceux qui ne servent plus. Ne jamais partager un compte administrateur.
- Si une clé fuit, la révoquer et la renouveler immédiatement. En cas de modification
  inattendue, sécuriser les accès et suspendre les déploiements concernés, conserver
  les preuves en privé, restaurer une version saine revue, puis vérifier le site servi.
  Appliquer le [guide de conformité](conformite.md) en cas de violation de données.

## Avant toute fonction réelle

- Formulaires et commandes nécessitent un service serveur distinct de Pages. Limiter
  débit et volumes par compte, origine réseau et globalement, avant toute écriture
  ou notification. Utiliser des compteurs partagés atomiques, des plafonds ajustables,
  une réponse 429 avec délai de reprise et des alertes sans contenu client.
  Ne déclencher un défi accessible qu’en cas d’abus avéré après revue des données.
- Pour chaque intention de commande, garantir en base l’unicité de la clé de requête
  dans le périmètre du client. Retourner le résultat existant lors d’une répétition
  identique, refuser une réutilisation différente. Recalculer prix et quantités,
  vérifier le stock en transaction et dédupliquer paiements, notifications et réservations.
- Valider les champs et tailles côté serveur, paramétrer les requêtes et encoder
  les sorties. Vérifier les droits sur chaque dossier et opération, notamment les
  factures propres à chaque entreprise. Préférer une authentification maintenue,
  MFA pour les administrateurs, cookies Secure, HttpOnly et SameSite adaptés,
  protection CSRF et expiration des sessions. Aucun privilège fondé sur l’interface.
- Sur l’hébergement applicatif, configurer les en-têtes HTTP dont CSP avec
  frame-ancestors, HTTPS et nosniff. Maintenir les dépendances, sauvegarder les données
  et tester la restauration. Définir les durées des journaux et surveiller les anomalies.
- Avant ouverture, tester localement avec données fictives les quotas et leur expiration,
  les doubles clics et requêtes simultanées, le refus intercompte, les totaux et
  l’absence d’effets secondaires après refus. Documenter les résultats et bloquer
  l’ouverture en cas d’échec. Ne pas effectuer de test de charge sur l’aperçu public.
