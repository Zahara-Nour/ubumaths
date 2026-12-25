On part d'une seule personne et on regarde tous les traits qui en partent : comme il n'y a que deux couleurs, l'une d'elles revient souvent. Cela suffit pour conclure.

1.
   a. **~5~ traits** partent de A, un vers chacune des autres personnes. Ces ~5~ traits sont rangés dans ~2~ couleurs. D'après le principe des tiroirs, **au moins ~3~ traits sont de la même couleur**.

   b. Si l'un des traits du triangle XYZ est bleu, par exemple celui qui relie X et Y, alors les trois traits entre A, X et Y sont bleus : **le triangle AXY est uni**, et ces trois personnes sont amies deux à deux.

      Si aucun de ces traits n'est bleu, ils sont tous les trois orange : **le triangle XYZ est uni**, et ces trois personnes sont inconnues deux à deux.

   c. Si les trois traits de même couleur sont orange, le raisonnement est le même en échangeant les deux couleurs. Dans tous les cas, il y a un triangle uni. **Parmi six personnes, il y en a toujours trois amies deux à deux, ou trois inconnues deux à deux.**

2. Voici le coloriage demandé.

   ```figure
   fenetre: -2.4 ; 2.4 ; -2.1 ; 2.4
   description: Un pentagone régulier. Les 5 côtés sont bleus, en trait plein ; les 5 diagonales sont orange, en pointillés.
   ---
   A = point(0, 2, etiquette="aucune", couleur="noir")
   B = point(1.902, 0.618, etiquette="aucune", couleur="noir")
   C = point(1.176, -1.618, etiquette="aucune", couleur="noir")
   D = point(-1.176, -1.618, etiquette="aucune", couleur="noir")
   E = point(-1.902, 0.618, etiquette="aucune", couleur="noir")
   segment(A, B, couleur="bleu", epaisseur=2)
   segment(B, C, couleur="bleu", epaisseur=2)
   segment(C, D, couleur="bleu", epaisseur=2)
   segment(D, E, couleur="bleu", epaisseur=2)
   segment(E, A, couleur="bleu", epaisseur=2)
   segment(A, C, couleur="orange", trait="pointilles", epaisseur=2)
   segment(C, E, couleur="orange", trait="pointilles", epaisseur=2)
   segment(E, B, couleur="orange", trait="pointilles", epaisseur=2)
   segment(B, D, couleur="orange", trait="pointilles", epaisseur=2)
   segment(D, A, couleur="orange", trait="pointilles", epaisseur=2)
   ```

   **Pas de triangle bleu.** Les deux voisins bleus d'un point sont les deux points placés juste avant et juste après lui sur le pentagone. Ces deux points ne sont pas voisins : ils sont reliés en orange. Deux traits bleus qui partent d'un même point ne se complètent donc jamais en un triangle bleu.

   **Pas de triangle orange.** Un point est relié en orange aux deux points du côté opposé. Ces deux points sont voisins : ils sont reliés en bleu. Deux traits orange qui partent d'un même point ne se complètent donc jamais en un triangle orange.

   **Aucun triangle n'est uni : le résultat n'est plus vrai avec cinq personnes.** Six est donc le plus petit nombre de personnes qui convient.

3.
   a. Un triangle est une combinaison de ~3~ points parmi ~6~ : il y a **$\dbinom{6}{3}=20$ triangles**.

      Un triangle uni ne contient **aucun** angle bicolore. Dans un triangle qui n'est pas uni, deux côtés ont la même couleur et le troisième a l'autre couleur. L'angle formé par les deux côtés de même couleur n'est pas bicolore ; les deux autres le sont. Il contient donc **exactement ~2~** angles bicolores.

   b. Pour former un angle bicolore en ce point, on choisit un trait bleu (~b~ choix), puis un trait orange (~5-b~ choix). D'après le principe multiplicatif, il y en a **~b(5-b)~**. On calcule ce nombre pour toutes les valeurs de ~b~ : il vaut ~0~ pour ~b=0~ et ~b=5~, ~4~ pour ~b=1~ et ~b=4~, ~6~ pour ~b=2~ et ~b=3~. **Il est donc toujours inférieur ou égal à ~6~.**

   c. Il y a ~6~ points, donc **au plus $6\times6=36$ angles bicolores**. Chaque angle bicolore appartient à un seul triangle, formé par les extrémités de ses deux traits. Chaque triangle qui n'est pas uni en contient ~2~. Le nombre de ces triangles est donc **au plus $\dfrac{36}{2}=18$**.

      Or il y a ~20~ triangles, et ~20-18=2~. **Il y a toujours au moins deux triangles unis.**

   d. Il y a $\dbinom{6}{2}=15$ traits, et ~2~ couleurs possibles pour chacun : **$2^{15}=32\,768$ coloriages**.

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
              z = lien[j, k]
              if x == y and y == z:
                  unis = unis + 1
          if unis < minimum:
              minimum = unis
      print(minimum)
      ```

      Le programme affiche **~2~**. Il confirme la question 3) c), et il montre en plus que l'on ne peut pas faire mieux : certains coloriages ont exactement deux triangles unis.

4.
   a. A est reliée à ~9~ personnes. Si A avait au plus ~3~ amis et au plus ~5~ inconnus, il n'y aurait que ~8~ personnes au plus. C'est impossible : **A a au moins ~4~ amis ou au moins ~6~ inconnus**.

   b. Si deux de ces quatre personnes sont amies, elles forment avec A **trois personnes amies deux à deux**. Sinon, ces quatre personnes sont toutes inconnues entre elles : ce sont **quatre personnes inconnues deux à deux**.

   c. D'après la question 1), parmi ces six personnes, il y en a trois amies deux à deux ou trois inconnues deux à deux. Dans le premier cas, c'est terminé. Dans le second, on ajoute A, qui est inconnue de ces trois personnes : on obtient **quatre personnes inconnues deux à deux**.

      **Dans tous les cas, le résultat est démontré pour dix personnes.**

5.
   a. A est reliée à ~16~ personnes. Si chacune des trois couleurs apparaissait au plus ~5~ fois, il y aurait au plus $3\times5=15$ traits. **Une couleur apparaît donc au moins ~6~ fois.**

   b. On suppose que cette couleur est le bleu ; le raisonnement est le même pour les deux autres. On regarde les traits qui relient entre elles six personnes jointes à A en bleu.

      Si l'un de ces traits est bleu, il forme avec A un triangle bleu. Sinon, ces traits n'ont que deux couleurs, orange et gris. On a alors six points et deux couleurs : d'après la question 1), il y a un triangle uni.

      **Parmi dix-sept personnes et avec trois sortes de liens, il y a toujours un triangle uni.**

6.
   a. Un trait correspond à une paire de personnes : il y en a **$\dbinom{10}{2}=45$**. Les lancers sont indépendants, donc la probabilité que les ~45~ traits soient tous bleus est $\dfrac{1}{2^{45}}$. C'est la même pour l'orange. Ces deux évènements sont incompatibles, donc la probabilité que le groupe soit uni est :

      $$\dfrac{1}{2^{45}}+\dfrac{1}{2^{45}}=\dfrac{2}{2^{45}}=\dfrac{1}{2^{44}}$$

   b. Il y a $\dbinom{100}{10}$ groupes de ~10~ personnes. La probabilité que l'un au moins soit uni est inférieure ou égale à la somme de leurs probabilités, qui sont toutes égales à $\dfrac{1}{2^{44}}$ :

      $$\dfrac{17\,310\,309\,456\,440}{2^{44}}\approx0.984$$

      **Cette probabilité est donc inférieure à ~0.99~.**

   c. L'évènement contraire, « aucun groupe de ~10~ personnes n'est uni », a donc une probabilité supérieure à ~0.01~. Cette probabilité n'est pas nulle : au moins un tirage réalise cet évènement. **Il existe donc une assemblée de ~100~ personnes sans ~10~ personnes amies deux à deux ni ~10~ personnes inconnues deux à deux.**

      **On n'a pourtant trouvé aucun exemple** : la preuve garantit qu'il en existe un, sans le montrer. C'est toute l'originalité de cette méthode, où le hasard sert à démontrer un résultat certain.
