# 0061 — Les notes de cours restent dans le Google Drive du prof

- **Statut** : acceptée
- **Date** : 2026-12-28 · **Décidée par** : David

## Contexte

David écrit sur tablette (GoodNotes) des notes pour ses élèves particuliers et veut qu'ils les
retrouvent dans leur espace, sans les stocker dans Supabase. GoodNotes sauvegarde seul, en PDF, dans
son Google Drive.

## Décision

1. Les PDF **restent dans Drive**. La base ne garde que l'association classe ↔ dossier et les notes
   masquées.
2. Chiphre les lit par un **compte de service** en lecture seule, à qui David partage les seuls
   dossiers d'élèves. Le PDF traverse le serveur : l'élève ne voit aucun lien Drive.
3. **Rubrique à part** dans « Mes cours », pas un chapitre.
4. Une note est lisible **dès son arrivée** ; « Masquer » la retire.

## Écarté

- **Un lien Drive par document dans un chapitre** : à refaire à chaque note, et lisible par
  quiconque a le lien.
- **Le compte Google du prof (OAuth)** : `drive.file` ne voit que les fichiers créés par l'appli ; il
  faudrait demander la lecture de tout son Drive.
- **« Publier » chaque note** : un oubli priverait l'élève de ses notes sans que le prof le sache.

## Conséquences

- Exception à la publication par élément (ADR 0005) : ranger une note dans le dossier la montre.
- Google en panne = notes indisponibles, le reste de la page marche.
- Le nom d'un dossier et d'une note part chez Google : pas de nom complet d'élève.
