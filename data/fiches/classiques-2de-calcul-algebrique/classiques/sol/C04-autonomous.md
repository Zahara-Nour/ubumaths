L'idée est de regarder la même figure de deux façons : triangle et petits demi-disques d'un côté, grand demi-disque et lunules de l'autre.

1.
   a. Un triangle rectangle est inscrit dans le cercle qui a pour diamètre son hypoténuse. $ABC$ est rectangle en $A$ et son hypoténuse est $[BC]$ : le point $A$ est donc sur le cercle de diamètre $[BC]$, du côté où on trace le demi-cercle.
   b. Un demi-disque de diamètre ~d~ a pour rayon $\dfrac{d}{2}$. Son aire est :

      $$\dfrac{1}{2}\times\pi\times\left(\dfrac{d}{2}\right)^2=\dfrac{1}{2}\times\dfrac{\pi d^2}{4}=\dfrac{\pi d^2}{8}$$

      Toute la figure est formée du triangle et des deux petits demi-disques. Si on lui retire le grand demi-disque, il reste les deux lunules. On note $\mathcal{A}$ l'aire de $ABC$. L'aire des lunules est donc :

      $$\begin{align*} &\mathcal{A}+\dfrac{\pi AB^2}{8}+\dfrac{\pi AC^2}{8}-\dfrac{\pi BC^2}{8} \\ &= \mathcal{A}+\dfrac{\pi}{8}(AB^2+AC^2-BC^2) \end{align*}$$

      D'après le théorème de Pythagore, $AB^2+AC^2=BC^2$, donc la parenthèse vaut ~0~. **L'aire totale des deux lunules est égale à l'aire du triangle.**

   c. L'aire des lunules est celle du triangle : $\dfrac{5\times12}{2}=30$. Elle vaut $30$ cm².

      Des surfaces aux bords courbes ont donc exactement l'aire d'un polygone. Pour le disque, on a longtemps cherché à construire un carré de même aire à la règle et au compas. En 1882, Lindemann a démontré que c'est impossible.

2. **Le disque.** La diagonale du carré est l'hypoténuse d'un triangle rectangle dont les deux autres côtés mesurent ~s~. Son carré est ~s^2+s^2=2s^2~, donc elle mesure $s\sqrt{2}$, car ~s>0~. C'est un diamètre du cercle. L'aire du disque est :

   $$\pi\times\left(\dfrac{s\sqrt{2}}{2}\right)^2=\pi\times\dfrac{2s^2}{4}=\dfrac{\pi s^2}{2}$$

   **Les demi-disques.** Chacun a pour diamètre ~s~. Les quatre ont ensemble pour aire :

   $$4\times\dfrac{\pi s^2}{8}=\dfrac{\pi s^2}{2}$$

   **Les lunules.** On ajoute au carré les quatre demi-disques, puis on retire le disque. Il reste les quatre lunules, d'aire totale :

   $$s^2+\dfrac{\pi s^2}{2}-\dfrac{\pi s^2}{2}=s^2$$

   Par symétrie, les quatre lunules ont la même aire : chacune a pour aire $\dfrac{s^2}{4}$.

3.
   a. Soit ~d~ le côté d'un triangle équilatéral. Sa hauteur coupe le côté opposé en son milieu. D'après le théorème de Pythagore, le carré de la hauteur est :

      $$d^2-\left(\dfrac{d}{2}\right)^2=d^2-\dfrac{d^2}{4}=\dfrac{3d^2}{4}$$

      La hauteur est donc $\dfrac{d\sqrt{3}}{2}$, et l'aire est :

      $$\dfrac{1}{2}\times d\times\dfrac{d\sqrt{3}}{2}=\dfrac{\sqrt{3}}{4}d^2$$

      On ajoute les aires construites sur $[AB]$ et sur $[AC]$, puis on utilise $AB^2+AC^2=BC^2$ :

      $$\begin{align*} &\dfrac{\sqrt{3}}{4}AB^2+\dfrac{\sqrt{3}}{4}AC^2 \\ &= \dfrac{\sqrt{3}}{4}(AB^2+AC^2) \\ &= \dfrac{\sqrt{3}}{4}BC^2 \end{align*}$$

      **L'aire du triangle équilatéral construit sur l'hypoténuse est la somme des aires des deux autres.**

   b. Le même calcul marche avec n'importe quel nombre ~k~ :

      $$\begin{align*} k\times AB^2+k\times AC^2 &= k\times(AB^2+AC^2) \\ &= k\times BC^2 \end{align*}$$

      **La relation est encore vraie.** Avec ~k=1~, les figures sont des carrés, et on retrouve le théorème de Pythagore. Avec $k=\dfrac{\pi}{8}$, ce sont des demi-disques.
