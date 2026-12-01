# Guide de contribution

Ce document décrit comment l'équipe travaille sur **gestion-notes**.

## 1. Première installation

1. Accepter l'invitation à l'organisation GitHub.
2. Configurer son identité Git avec l'e-mail associé à son compte GitHub :

   ```bash
   git config --global user.name "Prénom Nom"
   git config --global user.email "email-du-compte-github"
   ```

3. Cloner le dépôt :

   ```bash
   git clone https://github.com/Group6-gestion-notes/gestion-notes.git
   cd gestion-notes
   ```

4. Activer les hooks partagés (obligatoire, à faire une fois par clone) :

   ```bash
   git config core.hooksPath .githooks
   ```

## 2. Organisation des branches (GitFlow)

| Branche | Rôle |
|---|---|
| `main` | Versions publiées, protégée |
| `develop` | Intégration du travail en cours, protégée |
| `feature/<numéro>-<sujet>` | Une nouvelle fonctionnalité, créée depuis `develop` |
| `fix/<numéro>-<sujet>` | Une correction, créée depuis `develop` |
| `release/<version>` | Préparation d'une version, créée depuis `develop` |
| `hotfix/<version>` | Correctif en production, créé depuis `main` |

Personne ne pousse directement sur `main` ni sur `develop`. Pas de `git push --force` sur une branche partagée.

## 3. Messages de commit (Conventional Commits)

Format : `type(portée): description`

Types utilisés : `feat`, `fix`, `docs`, `test`, `refactor`, `chore`, `ci`.

Exemples :

```text
feat(notes): moyenne pondérée
fix(classement): classer les ex aequo
docs: ajouter CONTRIBUTING.md
```

Un commit = une modification logique.

## 4. Pull requests

1. Une branche par issue, créée depuis `develop` à jour.
2. Avant la revue, nettoyer la branche avec `git rebase -i develop` (pas de commit « wip » ou « correction typo »).
3. La pull request vise `develop` et contient `Closes #<numéro>` dans sa description.
4. Si de l'IA a été utilisée pour écrire du code, le signaler dans la description.
5. Elle est relue par **un autre membre** (jamais par son auteur), qui laisse de vrais commentaires.
6. La CI doit être verte avant la fusion.

## 5. Interdits

- Aucun secret dans le dépôt (clé, mot de passe, fichier `.env`), même pour un essai.
- Aucun fichier généré ou volumineux (plus de 5 Mo).
- Ne pas contourner les hooks avec `--no-verify` : la CI refait les vérifications.