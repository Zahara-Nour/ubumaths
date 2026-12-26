Le partage ne dépend pas de ce qui a été joué, mais de ce qui **pourrait encore se passer** : on calcule la probabilité que chacun a de l'emporter.

1.
   a. Il reste au plus deux parties. Si A gagne la première, le jeu est fini. Sur l'arbre, on note le gagnant de chaque partie.

      ```probtree
      A:1/2
      B:1/2
        A:1/2
        B:1/2
      ```

   b. A l'emporte s'il gagne la première partie, ou s'il la perd et gagne la suivante :

      $$\dfrac{1}{2}+\dfrac{1}{2}\times\dfrac{1}{2}=\dfrac{3}{4}$$

   c. A reçoit ~64~ pistoles s'il l'emporte, et rien sinon.

      | $s$ | $0$ | $64$ |
      | --- | --- | --- |
      | $P(S=s)$ | $\dfrac{1}{4}$ | $\dfrac{3}{4}$ |

      $$E(S)=0\times\dfrac{1}{4}+64\times\dfrac{3}{4}=48$$

      Le partage juste est **~48~ pistoles pour A et ~16~ pour B**.

2.
   a. Si A gagne, il a ~3~ parties et emporte tout. Si B gagne, le score devient 2 à 1 : c'est la situation de la question 1).
   b. À partir de 2 à 1, A l'emporte avec la probabilité $\dfrac{3}{4}$. Donc, à partir de 2 à 0 :

      $$\dfrac{1}{2}\times1+\dfrac{1}{2}\times\dfrac{3}{4}=\dfrac{7}{8}$$

      Comme $64\times\dfrac{7}{8}=56$, le partage juste est **~56~ pistoles pour A et ~8~ pour B**.

3.
   a. Le score devient **2 à 0** si A gagne, **1 à 1** si B gagne.
   b. À 1 à 1, les deux joueurs sont exactement dans la même situation : A l'emporte avec la probabilité $\dfrac{1}{2}$.
   c. La partie suivante est gagnée par A ou par B, avec la probabilité $\dfrac{1}{2}$ chacun. D'après la formule des probabilités totales, A l'emporte avec la probabilité :

      $$\dfrac{1}{2}\times\dfrac{7}{8}+\dfrac{1}{2}\times\dfrac{1}{2}=\dfrac{11}{16}$$

      Comme $64\times\dfrac{11}{16}=44$, le partage juste est **~44~ pistoles pour A et ~20~ pour B**. On remarque que ~44~ est la moyenne de ~56~ (la part de A à 2 à 0) et de ~32~ (sa part à 1 à 1).

4.
   a. Chaque partie a ~2~ résultats possibles, donc il y a ~2^4=16~ issues. Les parties sont indépendantes et équitables : chaque issue a la probabilité $\left(\dfrac{1}{2}\right)^4=\dfrac{1}{16}$. Elles sont **équiprobables**.
   b. A a déjà gagné une partie, B aucune.

      Si A gagne au moins ~2~ des ~4~ parties, il atteint ~3~ victoires. B en gagne alors au plus ~2~ : il n'atteint jamais ~3~. C'est A qui l'emporte.

      Si A gagne au plus une des ~4~ parties, il a au plus ~2~ victoires et B en a au moins ~3~ : c'est B qui l'emporte.

      En ~4~ parties, **un seul des deux joueurs peut atteindre ~3~ victoires**. Une fois qu'il les a, les parties suivantes ne permettent pas à l'autre de les atteindre aussi : elles ne changent pas le vainqueur.
   c. Il y a une issue où A ne gagne aucune partie, et ~4~ issues où il en gagne une seule (la première, la deuxième, la troisième ou la quatrième). Cela fait ~5~ issues, donc ~16-5=11~ issues où A gagne au moins ~2~ parties. A l'emporte avec la probabilité $\dfrac{11}{16}$ : on retrouve **~44~ et ~20~ pistoles**.

5.
   a. À 2 à 1, A recevrait $\dfrac{2}{3}\times64\approx42.67$ pistoles, au lieu de ~48~. À 1 à 0, il recevrait **les ~64~ pistoles**, alors qu'il n'a gagné qu'une partie et que B peut encore l'emporter. Ce partage n'est pas juste : il regarde le passé, et non les chances de chacun.
   b. A perd seulement s'il perd les deux parties, avec la probabilité $\left(\dfrac{1}{3}\right)^2=\dfrac{1}{9}$. Il l'emporte donc avec la probabilité $\dfrac{8}{9}$.

      $$64\times\dfrac{8}{9}=\dfrac{512}{9}\approx56.89$$

      Le partage juste est **environ ~56.89~ pistoles pour A et ~7.11~ pour B**.
