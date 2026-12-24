# Brief commun des rédacteurs — annales du bac <année>

Tu rédiges des annales du bac <année> (spécialité maths) pour le site Chiphre : énoncé, correction, classement. Travaille en français.

- Dossier de travail : `/Users/david/Coding/js/ubumaths-wt-annales-bac-<année>` (chemins absolus, le shell peut revenir ailleurs).
  Lis d'abord EN ENTIER `data/annales-bac/README.md` (la règle du jeu), puis les modèles validés
  `data/annales-bac/2025/2025-05-amerique-du-nord-j1-ex1` à `ex4` (`.md`, `.sol.md`, `.json`). Tes fichiers doivent leur ressembler,
  et vont dans `data/annales-bac/<année>/`.
- Sources tex : `/Users/david/Coding/js/ubumaths/extern/banque-bac/<année>/tex/` (un exercice = un fichier), version Typst dans `../typ/`,
  images dans `tex/png/`. PDF officiels : `<scratchpad>/pdf/<code>.pdf`. Le tex contient parfois des erreurs de transcription : l'officiel fait foi.
  Le texte extrait d'un PDF perd fractions et indices : regarde les pages en image (`pdftoppm -r 80 -png`).
- Référentiels de classement : `<scratchpad>/ref/points.txt` (code | nature | intitulé) et `<scratchpad>/ref/themes.txt` (groupe | clé | nom). N'invente aucun code.
- Titres déjà pris : `<scratchpad>/titres.txt`. Un titre doit être différent, et assez précis pour ne pas tomber sur celui d'un autre rédacteur.
- Serveur de dev déjà lancé sur 5176 : ne pas le relancer ni l'arrêter, ne jamais toucher à 5173.
  `pnpm voir "/apercu-annales/<base>"`, `pnpm check:ubumark data/annales-bac/<année>`.
- D'autres rédacteurs travaillent en même temps dans le même dossier sur d'autres fichiers : ne touche qu'aux tiens.
- Interdits : aucun commit, stash, push ni modification de code ou du README ; aucun check/build/lint complet ; aucune écriture en base ;
  n'ouvrir ni ne chercher aucun corrigé existant ; ne jamais nommer un site ou une plateforme source.
- Scripts de vérification et fichiers temporaires : ton sous-dossier dans `<scratchpad>/` (nom donné dans ta mission).

Fais tous les contrôles du README, image comprise, sur chaque exercice.

Rapport final court : par exercice, ce qui est vérifié (calculs, rendu regardé), les écarts au texte officiel, les hésitations ; puis les
pièges de rendu ou de syntaxe découverts qui manquent au README ; et honnêtement ce que tu n'as pas pu vérifier.
