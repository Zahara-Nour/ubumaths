On réunit six personnes au hasard. Deux personnes sont soit amies, soit inconnues l'une de l'autre. Peut-on être sûr qu'il y a parmi elles trois personnes toutes amies entre elles, ou trois personnes toutes inconnues entre elles ?

**Le dessin.** On représente chaque personne par un point, et on relie tous les points deux à deux : en bleu et en trait plein si les deux personnes sont amies, en orange et en pointillés si elles sont inconnues. Trois points forment un triangle. Un triangle est **uni** si ses trois côtés sont de la même couleur. La question devient : y a-t-il toujours un triangle uni ?

**Le principe des tiroirs.** On range des objets dans des tiroirs. Si ~5~ objets sont rangés dans ~2~ tiroirs, l'un des tiroirs en contient au moins ~3~ : sinon, chacun en contiendrait au plus ~2~, ce qui ferait au plus ~4~ objets. Ici, les objets seront des traits et les tiroirs des couleurs.

1. **Avec six personnes.** On choisit l'une des six personnes et on l'appelle A.
   a. Combien de traits partent de A ? Montrer qu'au moins trois de ces traits sont de la même couleur.
   b. On suppose que trois de ces traits sont bleus et relient A à trois personnes X, Y et Z. Que se passe-t-il si l'un des trois traits du triangle XYZ est bleu ? et si aucun n'est bleu ?
   c. Conclure pour six personnes, sans oublier l'autre couleur.
2. **Avec cinq personnes.** Placer cinq points aux sommets d'un pentagone régulier. Colorier les ~5~ côtés en bleu et les ~5~ diagonales en orange. Montrer qu'aucun triangle n'est uni. Le résultat de la question 1) est-il encore vrai avec cinq personnes ?
3. **Compter mieux.** On revient à six personnes. On va montrer qu'il y a toujours au moins **deux** triangles unis. On appelle **angle bicolore** deux traits de couleurs différentes qui partent d'un même point.
   a. Combien y a-t-il de triangles en tout ? Combien d'angles bicolores contient un triangle uni ? un triangle qui n'est pas uni ?
   b. De l'un des points partent ~b~ traits bleus et ~5-b~ traits orange. Montrer qu'il y a ~b(5-b)~ angles bicolores en ce point, et que ce nombre est inférieur ou égal à ~6~.
   c. En déduire qu'il y a au plus ~36~ angles bicolores en tout, puis au plus ~18~ triangles qui ne sont pas unis. Conclure.
   d. Combien y a-t-il de façons de colorier les traits qui relient six points ? Le programme suivant les essaie toutes et cherche le plus petit nombre de triangles unis. Les couleurs sont codées ~0~ et ~1~, les personnes sont numérotées de ~0~ à ~5~, et `lien[i, j]` est la couleur du trait entre `i` et `j`. Compléter les pointillés, puis exécuter le programme.

      ```python
      from itertools import combinations
      from itertools import product

      traits = list(combinations(range(6), 2))
      triangles = list(combinations(range(6), 3))
      minimum = 20
      for couleurs in product([0, 1], repeat=15):
          lien = dict(zip(traits, couleurs))
          unis = 0
          for i, j, k in triangles:
              x = lien[i, j]
              y = lien[i, k]
              z = ............
              if x == y and y == z:
                  unis = unis + 1
          if unis < minimum:
              minimum = ......
      print(minimum)
      ```

4. **Avec dix personnes.** On veut montrer que, parmi dix personnes, il y a toujours trois personnes amies deux à deux, ou **quatre** personnes inconnues deux à deux. On choisit une personne A.
   a. Montrer que A a au moins ~4~ amis parmi les autres, ou au moins ~6~ inconnus.
   b. On suppose que A a quatre amis. Conclure dans ce cas, selon que deux de ces quatre personnes sont amies ou non.
   c. On suppose que A a six inconnus. Conclure à l'aide de la question 1).
5. **Trois sortes de liens.** Dix-sept personnes sont réunies. Deux personnes sont amies, collègues ou inconnues : on utilise maintenant trois couleurs, par exemple bleu, orange et gris.
   a. On choisit une personne A. Montrer que ~6~ au moins des traits qui partent de A sont de la même couleur.
   b. En étudiant les traits qui relient ces six personnes entre elles, montrer qu'il y a toujours un triangle uni.
6. **Prouver grâce au hasard.** On cherche maintenant à éviter les groupes unis. Existe-t-il une assemblée de ~100~ personnes qui ne contient ni ~10~ personnes amies deux à deux, ni ~10~ personnes inconnues deux à deux ? Pour chaque paire de personnes, on tire la couleur du trait à pile ou face, avec une pièce équilibrée et des lancers indépendants. Un groupe de ~10~ personnes est **uni** si tous les traits qui relient ces personnes sont de la même couleur.

   *Un outil.* Pour deux évènements ~E~ et ~F~, $P(E\cup F)=P(E)+P(F)-P(E\cap F)$, donc $P(E\cup F)\leqslant P(E)+P(F)$. En ajoutant les évènements un par un, on obtient la même chose pour plusieurs évènements : la probabilité que l'un au moins se réalise est inférieure ou égale à la somme de leurs probabilités.

   a. On choisit un groupe de ~10~ personnes. Combien de traits relient ces personnes entre elles ? Montrer que la probabilité que ce groupe soit uni est $\dfrac{1}{2^{44}}$.
   b. On donne $\dbinom{100}{10}=17\,310\,309\,456\,440$. Montrer que la probabilité qu'un groupe au moins soit uni est inférieure à ~0.99~.
   c. En déduire que l'assemblée cherchée existe. A-t-on trouvé un exemple ?
