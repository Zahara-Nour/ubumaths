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

1. **Toujours le même choix.**
   a. La tireuse tire toujours à droite, et la gardienne le sait. De quel côté la gardienne plonge-t-elle ? Quelle est la garantie de cette stratégie pure ?
   b. Quelle est la garantie de la stratégie « toujours tirer à gauche » ?
   c. Cette fois, c'est la gardienne qui plonge toujours à droite, et la tireuse le sait. Que fait la tireuse ? Quelle est alors la probabilité de but ?
2. **À pile ou face.** Avant chaque penalty, la tireuse lance en secret une pièce équilibrée : pile, elle tire à gauche ; face, elle tire à droite. Son choix est donc indépendant de celui de la gardienne.
   a. La gardienne plonge à gauche. Représenter la situation par un arbre : d'abord le côté du tir, puis « but » ou « raté ». Calculer la probabilité de but.
   b. Calculer de même la probabilité de but si la gardienne plonge à droite.
   c. Quelle est la garantie de cette stratégie mixte ? Est-elle meilleure que les deux stratégies pures ?
3. **Bien doser le hasard.** La tireuse tire maintenant à gauche avec la probabilité ~x~, et à droite avec la probabilité ~1-x~, où ~x~ est un nombre de $[0\,;1]$. On note ~f(x)~ la probabilité de but si la gardienne plonge à gauche, et ~g(x)~ la probabilité de but si elle plonge à droite.
   a. Montrer que ~f(x)=0.9-0.3x~ et que ~g(x)=0.7+0.2x~.
   b. Tracer les droites qui représentent ~f~ et ~g~, pour ~x~ de ~0~ à ~1~. En ordonnée, aller de ~0.5~ à ~1~. Repasser en couleur, pour chaque ~x~, la droite la plus **basse** : on obtient la garantie.
   c. La stratégie prudente correspond au point le plus haut de la ligne colorée. Calculer la valeur de ~x~ en ce point, puis la garantie. Interpréter.
4. **Et la gardienne ?** Elle aussi choisit au hasard : elle plonge à gauche avec la probabilité ~y~, et à droite avec la probabilité ~1-y~. Elle suppose que la tireuse connaît ~y~ et choisit le côté le plus favorable.
   a. Montrer que la probabilité de but est ~0.9-0.3y~ si la tireuse tire à gauche, et ~0.7+0.2y~ si elle tire à droite. Que remarque-t-on ?
   b. La gardienne veut que la plus **grande** de ces deux probabilités soit aussi petite que possible. En s'aidant du graphique de la question 3) b), trouver la valeur de ~y~ à choisir. Quelle est alors la probabilité de but ?
   c. On dit que deux stratégies forment un **équilibre** quand aucune des deux joueuses n'a intérêt à changer de stratégie si l'autre garde la sienne. Expliquer pourquoi les stratégies trouvées aux questions 3) c) et 4) b) forment un équilibre.
5. **Au hasard ne veut pas dire « en alternant ».** La tireuse tire quatre penaltys. À chaque fois, elle applique la stratégie prudente de la question 3) c). Ses quatre choix sont indépendants.
   a. Calculer la probabilité que ses choix soient, dans l'ordre, gauche, droite, gauche, droite. En déduire la probabilité que ses quatre tirs alternent, en commençant par la gauche ou par la droite.
   b. Une autre tireuse alterne toujours : gauche, droite, gauche, droite, et ainsi de suite. La gardienne finit par le remarquer. Quelle est alors la probabilité de but à chaque tir ? Comparer à la garantie de la question 3) c).
   c. La tireuse arrête un chronomètre sans le regarder, puis lit le dernier chiffre, celui des centièmes. On admet que les dix chiffres de ~0~ à ~9~ sont équiprobables. Comment peut-elle s'en servir pour appliquer la stratégie prudente ?
