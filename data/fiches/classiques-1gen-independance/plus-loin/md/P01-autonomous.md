La **théorie des jeux** étudie les choix de joueurs dont le résultat dépend aussi des choix des autres. En 1928, John von Neumann démontre un résultat étonnant : dans tout jeu fini à deux joueurs où l'un gagne ce que l'autre perd, il existe une meilleure façon de jouer, à condition d'avoir le droit de choisir au hasard.

**La situation.** Au football, une tireuse et une gardienne s'affrontent sur un penalty. En même temps, la tireuse choisit de tirer à gauche ou à droite, et la gardienne choisit de plonger à gauche ou à droite. Les côtés sont vus de la tireuse. Le tableau donne la probabilité de but dans chaque cas (données inventées).

| Probabilité de but | Gardienne à gauche | Gardienne à droite |
| --- | --- | --- |
| Tir à gauche | $0.6$ | $0.9$ |
| Tir à droite | $0.9$ | $0.7$ |

La tireuse veut une grande probabilité de but, la gardienne en veut une petite.

**Le vocabulaire.** Ces mots ne sont pas au programme : voici ce qu'ils veulent dire.

- Une **stratégie pure** consiste à faire toujours le même choix. Exemple : toujours tirer à gauche.
- Une **stratégie mixte** consiste à choisir au hasard, avec des probabilités fixées à l'avance. Exemple : tirer à gauche si une pièce tombe sur pile, à droite sinon.
- La **garantie** d'une stratégie de la tireuse est la probabilité de but quand la gardienne s'y adapte le mieux possible. La gardienne connaît la stratégie, mais pas le résultat du tirage au sort. Pour trouver la garantie, on calcule la probabilité de but si la gardienne plonge à gauche, puis si elle plonge à droite, et on garde la **plus petite** des deux.
- La **stratégie prudente** est celle dont la garantie est la plus grande.

1. **Sans et avec le hasard.** Déterminer la garantie de chacune des deux stratégies pures de la tireuse. Elle décide ensuite de lancer en secret une pièce équilibrée avant chaque penalty : pile, elle tire à gauche ; face, elle tire à droite. Quelle est la garantie de cette stratégie mixte ? Comparer.
2. **Bien doser le hasard.** La tireuse tire à gauche avec la probabilité ~x~, où ~x~ est un nombre de $[0\,;1]$, et à droite avec la probabilité ~1-x~. Son choix est indépendant de celui de la gardienne.
   a. Exprimer en fonction de ~x~ la probabilité de but ~f(x)~ si la gardienne plonge à gauche, puis la probabilité de but ~g(x)~ si elle plonge à droite.
   b. À l'aide d'un graphique et d'un calcul, trouver la stratégie prudente et sa garantie.
   c. La tireuse applique cette stratégie à quatre penaltys, avec des choix indépendants. Quelle est la probabilité que ses tirs alternent, c'est-à-dire que deux tirs de suite ne soient jamais du même côté ? Une autre tireuse alterne toujours. Pourquoi est-ce une mauvaise idée ?
3. **Et la gardienne ?** Elle plonge à gauche avec la probabilité ~y~, et à droite avec la probabilité ~1-y~. Elle suppose que la tireuse connaît ~y~ et choisit le côté le plus favorable : la probabilité de but est alors la plus **grande** des deux probabilités obtenues, l'une pour un tir à gauche, l'autre pour un tir à droite.
   a. Quelle valeur de ~y~ rend cette probabilité de but aussi petite que possible ? Combien vaut-elle alors ?
   b. On dit que deux stratégies forment un **équilibre** quand aucune des deux joueuses n'a intérêt à changer de stratégie si l'autre garde la sienne. Les stratégies trouvées aux questions 2) b) et 3) a) forment-elles un équilibre ?
4. **Après l'entraînement.** La tireuse a travaillé son tir à droite. Quand elle tire à droite et que la gardienne plonge à droite, la probabilité de but passe de ~0.7~ à ~0.8~. Les autres probabilités ne changent pas. Trouver la nouvelle stratégie prudente de la tireuse et sa garantie. La tireuse doit-elle maintenant tirer toujours à droite ?
