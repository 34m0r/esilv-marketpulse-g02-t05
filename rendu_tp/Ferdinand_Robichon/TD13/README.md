# TD13 - Ferdinand Robichon

Dépôt du TD13 individuel : https://github.com/Ferdinand-robichon/marketpulse-td13

Ce dépôt part du projet MarketPulse de l'équipe. Il contient les deux workflows, les tests, les tags et les pull requests du TD.

## Étape 1 : lint

PR : https://github.com/Ferdinand-robichon/marketpulse-td13/pull/1

Le job `lint` lance `ruff check .` puis `ruff format --check .`. Avec un `import os` inutile, le job échoue avec la règle F401. L'import est ensuite supprimé et le job repasse au vert.

![Lint rouge](01_lint_rouge.png)

## Étape 2 : tests

PR : https://github.com/Ferdinand-robichon/marketpulse-td13/pull/2

Les tests sont dans `tests/test_analytics.py`. Ils couvrent un cas nominal, une valeur calculée à la main, un cas limite et un cas d'erreur. Avec un calcul faux dans `calculate_period_return`, `lint` reste vert et `test` passe au rouge.

![Test rouge](02_test_rouge.png)

## Étape 3 : tag automatique

PR : https://github.com/Ferdinand-robichon/marketpulse-td13/pull/3

À chaque merge dans `main`, `release.yml` relance la CI, calcule la version avec `scripts/next_version.sh` et crée le tag. La branche `main` est protégée : il faut une PR avec `lint` et `test` au vert.

![Release avec tag](03_release_tag.png)

## Scénario de validation

| PR | Résultat |
|---|---|
| [#4 feat: add a max drawdown function](https://github.com/Ferdinand-robichon/marketpulse-td13/pull/4) | tag v0.2.0 |
| [#5 fix: handle a missing close price in period return](https://github.com/Ferdinand-robichon/marketpulse-td13/pull/5) | tag v0.2.1 |
| [#6 docs: explain the CI in the README](https://github.com/Ferdinand-robichon/marketpulse-td13/pull/6) | pas de tag |
| [#7 fix: wrong result in a function](https://github.com/Ferdinand-robichon/marketpulse-td13/pull/7) | CI rouge, merge bloqué |

Le tag v0.1.0 a été créé dès le merge de l'étape 3, car l'historique contenait déjà des commits `feat:`.

![Tags](05_tags.png)

![PR docs sans tag](04_docs_sans_tag.png)

![Merge bloqué](06_merge_bloque.png)

## Réponses aux questions

**Question 1. Pourquoi `ruff format --check .` et non `ruff format .` ?**
Avec `--check`, ruff vérifie le format sans modifier les fichiers, et le job échoue si un fichier est mal formaté. Sans `--check`, ruff corrigerait les fichiers sur la machine de GitHub, le job serait vert, et les corrections seraient perdues à la fin du job.

**Question 2. Pourquoi `def check_result():` est-il un problème ?**
Pytest ne lance que les fonctions dont le nom commence par `test`. `check_result` n'est donc jamais exécutée. La CI est verte alors que rien n'a été vérifié.

**Question 3. Pourquoi `fetch-depth: 0` dans le job `version` ?**
Par défaut, `actions/checkout` ne récupère que le dernier commit, sans les tags. Le job `version` a besoin du dernier tag et de tous les commits faits depuis. Le lint et les tests ont seulement besoin du code actuel.

**Question 4. Pourquoi `release.yml` appelle-t-il `ci.yml` avec `uses:` ?**
La CI fait ainsi partie du même workflow, et `needs: ci` empêche de créer un tag si elle échoue. Si `ci.yml` tournait à part sur `main`, les deux workflows seraient indépendants et un tag pourrait être créé sur du code cassé. Cela évite aussi de recopier les jobs.
