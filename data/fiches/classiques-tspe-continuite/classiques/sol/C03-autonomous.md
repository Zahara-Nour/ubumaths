On associe à chaque position de la table un nombre qui est nul quand la table est stable. Un quart de tour change ce nombre en son opposé, donc il s'annule entre les deux positions.

1. **Traduire la stabilité.** La table est stable, donc chaque pied touche le sol : les bouts ~A~ et ~C~ sont aux hauteurs ~z(x)~ et $z(x+\pi)$. Le centre ~O~ est le milieu de $[AC]$, donc sa hauteur est la moyenne de ces deux hauteurs :

   $$\dfrac{z(x)+z(x+\pi)}{2}$$

   Le centre ~O~ est aussi le milieu de $[BD]$, donc sa hauteur est également :

   $$\dfrac{z\left(x+\frac{\pi}{2}\right)+z\left(x+\frac{3\pi}{2}\right)}{2}$$

   Ces deux expressions donnent la hauteur du même point ~O~, donc elles sont égales. On multiplie par ~2~ :

   $$z(x)+z(x+\pi)=z\left(x+\dfrac{\pi}{2}\right)+z\left(x+\dfrac{3\pi}{2}\right)$$

   La différence des deux membres est ~b(x)~. **Si la table est stable, alors ~b(x)=0~.**

   **Un quart de tour change le signe.** On remplace ~x~ par $x+\dfrac{\pi}{2}$ dans l'expression de ~b~ :

   $$\begin{align*} b\left(x+\dfrac{\pi}{2}\right) &= z\left(x+\dfrac{\pi}{2}\right)+z\left(x+\dfrac{3\pi}{2}\right) \\ &-z(x+\pi)-z(x+2\pi) \end{align*}$$

   Or $z(x+2\pi)=z(x)$. On reconnaît les quatre termes de ~b(x)~, avec les signes contraires : **$b\left(x+\dfrac{\pi}{2}\right)=-b(x)$**.

   **Il existe une position stable.** La fonction ~z~ est continue sur $\mathbb{R}$, et les fonctions affines aussi. Les fonctions $x\mapsto z(x+\pi)$, $x\mapsto z\left(x+\dfrac{\pi}{2}\right)$ et $x\mapsto z\left(x+\dfrac{3\pi}{2}\right)$ sont continues, comme composées de fonctions continues. **Donc ~b~ est continue sur $\mathbb{R}$**, comme somme et différence de fonctions continues.

   Au départ, le pied ~A~ est au point d'angle $x_0$. Un quart de tour l'amène au point d'angle $x_0+\dfrac{\pi}{2}$. La fonction ~b~ est continue sur l'intervalle $\left[x_0\,;x_0+\dfrac{\pi}{2}\right]$, et ses valeurs aux deux bornes, $b(x_0)$ et $-b(x_0)$, sont opposées : ~0~ est compris entre elles. D'après le théorème des valeurs intermédiaires, il existe un réel $x_1$ de cet intervalle tel que $b(x_1)=0$.

   **Quand le pied ~A~ est au point d'angle $x_1$, la table est stable** : on l'a tournée d'un quart de tour au plus.

2. Quand ~x=0~, les pieds ~A~, ~B~, ~C~ et ~D~ sont aux points d'angles ~0~, $\dfrac{\pi}{2}$, $\pi$ et $\dfrac{3\pi}{2}$.

   $$\begin{align*} z(0) &= 2\cos(0)+\cos(0)=3 \\ z\left(\dfrac{\pi}{2}\right) &= 2\cos(\pi)+\cos\left(\dfrac{\pi}{2}\right)=-2 \\ z(\pi) &= 2\cos(2\pi)+\cos(\pi)=1 \\ z\left(\dfrac{3\pi}{2}\right) &= 2\cos(3\pi)+\cos\left(\dfrac{3\pi}{2}\right)=-2 \end{align*}$$

   Donc ~b(0)=3+1-(-2)-(-2)=8~. Ce nombre n'est pas nul : **la table est bancale**.

   On cherche les réels ~x~ tels que ~b(x)=0~. Pour tout réel ~x~, $\cos(2x+2\pi)=\cos(2x)$ et $\cos(x+\pi)=-\cos(x)$. Donc :

   $$\begin{align*} z(x)+z(x+\pi) &= 2\cos(2x)+\cos(x) \\ &+2\cos(2x)-\cos(x) \\ &= 4\cos(2x) \end{align*}$$

   On remplace ~x~ par $x+\dfrac{\pi}{2}$ dans cette égalité :

   $$\begin{align*} z\left(x+\dfrac{\pi}{2}\right)+z\left(x+\dfrac{3\pi}{2}\right) &= 4\cos(2x+\pi) \\ &= -4\cos(2x) \end{align*}$$

   Par différence, $b(x)=4\cos(2x)-(-4\cos(2x))$, c'est-à-dire **$b(x)=8\cos(2x)$**.

   Si ~x~ est dans $\left[0\,;\dfrac{\pi}{2}\right]$, alors $2x$ est dans $[0\,;\pi]$. Dans cet intervalle, le cosinus s'annule seulement en $\dfrac{\pi}{2}$. Donc ~b(x)=0~ équivaut à $2x=\dfrac{\pi}{2}$, c'est-à-dire $x=\dfrac{\pi}{4}$. **Il faut tourner la table de $\dfrac{\pi}{4}$, soit un huitième de tour.**

   On calcule les hauteurs du sol sous ~A~, ~B~, ~C~ et ~D~ dans cette position :

   $$\begin{align*} z\left(\dfrac{\pi}{4}\right) &= 2\cos\left(\dfrac{\pi}{2}\right)+\cos\left(\dfrac{\pi}{4}\right)=\dfrac{\sqrt{2}}{2} \\ z\left(\dfrac{3\pi}{4}\right) &= 2\cos\left(\dfrac{3\pi}{2}\right)+\cos\left(\dfrac{3\pi}{4}\right)=-\dfrac{\sqrt{2}}{2} \\ z\left(\dfrac{5\pi}{4}\right) &= 2\cos\left(\dfrac{5\pi}{2}\right)+\cos\left(\dfrac{5\pi}{4}\right)=-\dfrac{\sqrt{2}}{2} \\ z\left(\dfrac{7\pi}{4}\right) &= 2\cos\left(\dfrac{7\pi}{2}\right)+\cos\left(\dfrac{7\pi}{4}\right)=\dfrac{\sqrt{2}}{2} \end{align*}$$

   La somme des hauteurs sous ~A~ et ~C~ est nulle, et la somme des hauteurs sous ~B~ et ~D~ aussi : la table est bien stable. Mais les quatre hauteurs ne sont pas égales : **la table ne bouge plus, mais elle n'est pas horizontale**.

3. Au passage de la marche, la hauteur du sol saute d'une valeur à une autre : **la fonction ~z~ n'est pas continue**. La fonction ~b~ peut alors ne pas être continue, et le théorème des valeurs intermédiaires ne s'applique plus : ~b~ peut passer d'un nombre positif à un nombre négatif sans s'annuler. On ne peut plus affirmer qu'une position stable existe.

4. Pour tout réel ~x~, on pose ~r(x)=s(x)-s(x+c)~ : la table est stable si et seulement si ~r(x)=0~. Si $c\neq\dfrac{\pi}{2}$, tourner la table d'un angle ~c~ ne change plus ~r(x)~ en son opposé. Il faut donc trouver autrement deux réels où ~r~ prend des signes contraires : le maximum de ~s~ les donne.

   Le nombre ~s(m)~ est le maximum de ~s~, donc $s(m)\geqslant s(x)$ pour tout réel ~x~.

   - $r(m)=s(m)-s(m+c)$, donc $r(m)\geqslant0$.
   - $r(m-c)=s(m-c)-s(m)$, donc $r(m-c)\leqslant0$.

   La fonction ~s~ est continue, comme somme de fonctions continues, donc ~r~ est continue sur $[m-c\,;m]$, comme différence de fonctions continues. De plus, ~0~ est compris entre ~r(m-c)~ et ~r(m)~. D'après le théorème des valeurs intermédiaires, il existe un réel $x_2$ de $[m-c\,;m]$ tel que $r(x_2)=0$, c'est-à-dire $s(x_2)=s(x_2+c)$.

   **Quand le pied ~A~ est au point d'angle $x_2$, la table rectangulaire est stable.** On ne sait pas trouver $x_2$ par le calcul en général, mais il suffit de tourner la table jusqu'à ce qu'elle ne bouge plus.
