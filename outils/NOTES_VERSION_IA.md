# Notes de version assistées par IA

Option retenue pour le bonus : produire un brouillon de notes de version à partir des titres des commits d’une plage Git. La publication reste manuelle.

## Configuration

Prérequis : Node.js 22 ou plus récent, Git et un accès autorisé à une API de complétion de chat compatible avec les champs `model`, `messages`, `max_tokens` et la réponse `choices[0].message.content` (fin `stop`). Aucune dépendance npm n’est requise.

Configurer dans le terminal les variables `IA_ENDPOINT` (URL HTTPS complète de complétion), `IA_MODEL` (modèle autorisé par le fournisseur) et `IA_API_KEY` (clé privée). Ne jamais committer la clé. Le script ne charge pas automatiquement de fichier `.env`.

GitHub Models, prévu dans l’issue de départ, a été retiré le 30 juillet 2026 : [annonce officielle](https://github.blog/changelog/2026-07-01-github-models-is-being-fully-retired-on-july-30-2026/). Le remplacement du fournisseur doit être validé avec l’enseignant si GitHub Models est une condition du bonus.

## Utilisation

Depuis la racine du dépôt, choisir une plage correspondant réellement à la version préparée :

```bash
node outils/notes_version_ia.mjs v0.9.0 HEAD notes-version.md
```

Le tag de départ doit exister. Le fichier de sortie doit être nouveau : un brouillon existant ne sera pas écrasé. Seuls les empreintes et titres des commits sans fusion sont transmis au fournisseur ; aucun diff ni fichier source n’est envoyé. Vérifier néanmoins l’absence de secrets et de données personnelles dans les titres avant l’appel. L’appel peut être facturé selon le fournisseur.

Le script limite l’entrée à 20 000 caractères, la sortie demandée à 1 500 tokens et l’attente réseau à 60 secondes. Il refuse les redirections et les réponses tronquées. Une erreur d’API ne produit pas de faux brouillon de secours.

## Relecture et preuves

Comparer le brouillon avec `git log BASE..CIBLE` et les PR fusionnées. Corriger les catégories, supprimer les affirmations non étayées et compléter les changements absents. Exécuter les tests du projet séparément. Un membre de l’équipe valide ensuite le texte avant de le joindre à une release.

Pour la démonstration, conserver une plage Git, le nom du modèle, la date, le brouillon anonymisé et les corrections humaines. Ne pas enregistrer la clé. L’accès à une API n’a pas été testé pendant la préparation : aucune génération réelle ni économie de temps n’est revendiquée.

La page [Critique de l’automatisation IA](https://github.com/Group6-gestion-notes/gestion-notes/wiki/Critique-de-l-automatisation-IA) détaille les limites et le protocole d’évaluation.
