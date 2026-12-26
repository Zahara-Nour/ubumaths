L'idée est de regarder la même figure de deux façons : triangle et petits demi-disques d'un côté, grand demi-disque et lunules de l'autre.

1.
   a. Un triangle rectangle est inscrit dans le cercle qui a pour diamètre son hypoténuse. Le triangle $ABC$ est rectangle en $A$ et son hypoténuse est $[BC]$ : le point $A$ est donc sur le cercle de diamètre $[BC]$. Comme le demi-cercle est tracé du côté de $A$, il passe par $A$.
   b. D'après le théorème de Pythagore dans $ABC$ rectangle en $A$ :

      $$BC^2=6^2+8^2=36+64=100$$

      Une longueur est positive, donc $BC=10$ cm.

2.
   a. L'aire du triangle est $\dfrac{6\times8}{2}=24$ cm². Les demi-disques ont pour rayons ~3~ cm, ~4~ cm et ~5~ cm. Leurs aires, en cm², sont :

      - sur $[AB]$ : $\dfrac{\pi\times3^2}{2}=4.5\pi$ ;
      - sur $[AC]$ : $\dfrac{\pi\times4^2}{2}=8\pi$ ;
      - sur $[BC]$ : $\dfrac{\pi\times5^2}{2}=12.5\pi$.

   b. Le grand demi-disque recouvre le triangle et une partie des petits demi-disques. Quand on le retire, **il reste exactement les deux lunules**.
   c. L'aire totale des lunules, en cm², est donc :

      $$\begin{align*} &24+4.5\pi+8\pi-12.5\pi \\ &= 24+12.5\pi-12.5\pi \\ &= 24 \end{align*}$$

      Les deux lunules ont ensemble une aire de $24$ cm², la même que le triangle. Le nombre $\pi$ a disparu.

3.
   a. Un demi-disque de diamètre ~d~ a pour rayon $\dfrac{d}{2}$. Son aire est la moitié de celle du disque :

      $$\dfrac{1}{2}\times\pi\times\left(\dfrac{d}{2}\right)^2=\dfrac{1}{2}\times\dfrac{\pi d^2}{4}=\dfrac{\pi d^2}{8}$$

   b. On note $\mathcal{A}$ l'aire de $ABC$. Comme dans l'exemple, on ajoute au triangle les deux petits demi-disques, puis on retire le grand. L'aire des lunules est :

      $$\begin{align*} &\mathcal{A}+\dfrac{\pi AB^2}{8}+\dfrac{\pi AC^2}{8}-\dfrac{\pi BC^2}{8} \\ &= \mathcal{A}+\dfrac{\pi}{8}(AB^2+AC^2-BC^2) \end{align*}$$

   c. Le triangle est rectangle en $A$. D'après le théorème de Pythagore, $AB^2+AC^2=BC^2$, donc la parenthèse vaut ~0~. **L'aire totale des deux lunules est toujours égale à l'aire du triangle.**

      Des surfaces aux bords courbes ont donc exactement l'aire d'un polygone. Pour le disque, on a longtemps cherché à construire un carré de même aire à la règle et au compas. En 1882, Lindemann a démontré que c'est impossible.

4.
   a. La diagonale est l'hypoténuse d'un triangle rectangle dont les deux autres côtés mesurent ~s~. Son carré est donc ~s^2+s^2=2s^2~, et la diagonale est $s\sqrt{2}$, car ~s>0~.

      La diagonale est un diamètre du cercle. Le rayon est $\dfrac{s\sqrt{2}}{2}$, et l'aire du disque est :

      $$\pi\times\left(\dfrac{s\sqrt{2}}{2}\right)^2=\pi\times\dfrac{2s^2}{4}=\dfrac{\pi s^2}{2}$$

   b. Chaque demi-disque a pour diamètre ~s~, donc pour aire $\dfrac{\pi s^2}{8}$. Les quatre ont ensemble pour aire :

      $$4\times\dfrac{\pi s^2}{8}=\dfrac{\pi s^2}{2}$$

      **C'est la même aire que celle du disque.**

   c. On ajoute au carré les quatre demi-disques, puis on retire le disque. Il reste les quatre lunules, d'aire :

      $$s^2+\dfrac{\pi s^2}{2}-\dfrac{\pi s^2}{2}=s^2$$

      **Les quatre lunules ont ensemble la même aire que le carré.** Par symétrie, elles ont toutes la même aire : chacune a pour aire $\dfrac{s^2}{4}$.

5.
   a. Dans un triangle équilatéral, la hauteur coupe le côté opposé en son milieu. Elle forme un triangle rectangle d'hypoténuse ~d~, dont un côté mesure $\dfrac{d}{2}$. D'après le théorème de Pythagore, le carré de la hauteur est :

      $$d^2-\left(\dfrac{d}{2}\right)^2=d^2-\dfrac{d^2}{4}=\dfrac{3d^2}{4}$$

      La hauteur est donc $\dfrac{d\sqrt{3}}{2}$, et l'aire est :

      $$\dfrac{1}{2}\times d\times\dfrac{d\sqrt{3}}{2}=\dfrac{\sqrt{3}}{4}d^2$$

   b. On ajoute les aires des triangles construits sur $[AB]$ et sur $[AC]$, puis on utilise $AB^2+AC^2=BC^2$ :

      $$\begin{align*} &\dfrac{\sqrt{3}}{4}AB^2+\dfrac{\sqrt{3}}{4}AC^2 \\ &= \dfrac{\sqrt{3}}{4}(AB^2+AC^2) \\ &= \dfrac{\sqrt{3}}{4}BC^2 \end{align*}$$

      **C'est l'aire du triangle équilatéral construit sur l'hypoténuse.**

   c. Le même calcul marche avec n'importe quel nombre ~k~ :

      $$\begin{align*} k\times AB^2+k\times AC^2 &= k\times(AB^2+AC^2) \\ &= k\times BC^2 \end{align*}$$

      **Le résultat est encore vrai.** Avec ~k=1~, les figures sont des carrés, et on retrouve le théorème de Pythagore. Avec $k=\dfrac{\pi}{8}$, ce sont des demi-disques.
