1. Entre ~0~ et ~1~, l'unité est partagée en trois parties égales : une graduation représente $\dfrac{1}{3}$. On compte les graduations à partir de ~0~ :

   | Point | Abscisse |
   |:---:|:---:|
   | $K$ | $-1$ |
   | $L$ | $-\dfrac{2}{3}$ |
   | $M$ | $\dfrac{1}{3}$ |
   | $N$ | $\dfrac{3}{2}$ |
   | $O$ | $\dfrac{7}{3}$ |
   | $P$ | $3$ |

   Le point $N$ n'est pas sur une graduation : il est au milieu de celles de $\dfrac{4}{3}$ et de $\dfrac{5}{3}$, donc son abscisse est $\dfrac{1}{2}\left(\dfrac{4}{3}+\dfrac{5}{3}\right)=\dfrac{3}{2}$.
2. On choisit une unité facile à partager, par exemple 20 petits carreaux (on doit pouvoir la partager en quatre et en cinq).

   ```line
   start: -2
   end: 4
   step: 1
   points: A=3, B=-3/2, C=5/4, D=-2/5
   ```

   - $A$ : ~3~ se place sur la graduation ~3~.
   - $B$ : ~-1.5~ est au milieu de ~-2~ et de ~-1~.
   - $C$ : $\dfrac{5}{4}=1+\dfrac{1}{4}$, on partage l'unité entre ~1~ et ~2~ en quatre parties égales et on prend la première graduation après ~1~.
   - $D$ : $\dfrac{-2}{5}=-0.4$, on partage l'unité entre ~-1~ et ~0~ en cinq parties égales et on prend la deuxième graduation à gauche de ~0~.
   - $E$ : $\sqrt{2}$ n'est pas un nombre rationnel, aucune graduation ne le donne : on trace un carré de côté ~1~ ayant pour côté le segment d'extrémités ~0~ et ~1~. D'après le théorème de Pythagore, sa diagonale mesure $\sqrt{1^2+1^2}=\sqrt{2}$. On la reporte au compas à partir de ~0~, vers la droite.

     ```line
     start: 0
     end: 2
     step: 1
     points: E=sqrt(2)
     ```
