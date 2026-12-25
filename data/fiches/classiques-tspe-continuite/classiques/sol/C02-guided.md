On étudie la différence des températures en deux points opposés : elle change de signe quand on échange les deux points, donc elle s'annule.

1.
   a. L'égalité ~g(x)=0~ signifie $T(x+\pi)=T(x)$ : **il fait la même température au point repéré par ~x~ et au point opposé**, repéré par $x+\pi$.

      Si ~x~ est dans $[0\,;\pi]$, alors $x+\pi$ est dans $[\pi\,;2\pi]$ : ~g(x)~ existe. La fonction $x\mapsto T(x+\pi)$ est continue, comme composée de fonctions continues. **Donc ~g~ est continue sur $[0\,;\pi]$**, comme différence de fonctions continues.

   b. On calcule $g(0)=T(\pi)-T(0)$ et $g(\pi)=T(2\pi)-T(\pi)$. Or $T(2\pi)=T(0)$, donc :

      $$g(\pi)=T(0)-T(\pi)=-g(0)$$

   c. La fonction ~g~ est continue sur $[0\,;\pi]$. Les nombres ~g(0)~ et $g(\pi)$ sont opposés, donc ~0~ est compris entre eux. D'après le théorème des valeurs intermédiaires, il existe un réel ~c~ de $[0\,;\pi]$ tel que ~g(c)=0~, c'est-à-dire $T(c+\pi)=T(c)$.

      **Les points repérés par ~c~ et $c+\pi$ sont opposés et il y fait la même température.**

2.
   a. Pour tout réel ~x~, $\cos(x+\pi)=-\cos(x)$ et $\sin(2(x+\pi))=\sin(2x+2\pi)=\sin(2x)$. Donc :

      $$\begin{align*} T(x+\pi) &= 26-3\cos(x)+2\sin(2x) \\ g(x) &= T(x+\pi)-T(x) \\ &= -3\cos(x)-3\cos(x) \\ &= -6\cos(x) \end{align*}$$

   b. Sur $[0\,;\pi]$, le cosinus s'annule seulement en $\dfrac{\pi}{2}$. Donc ~g(x)=0~ équivaut à $x=\dfrac{\pi}{2}$. Le point opposé est repéré par $\dfrac{\pi}{2}+\pi=\dfrac{3\pi}{2}$. On calcule :

      $$\begin{align*} T\left(\dfrac{\pi}{2}\right) &= 26+3\times0+2\sin(\pi)=26 \\ T\left(\dfrac{3\pi}{2}\right) &= 26+3\times0+2\sin(3\pi)=26 \end{align*}$$

      Chaque paire de points opposés contient un point repéré par un angle de $[0\,;\pi]$, donc on les a toutes trouvées. **Il y a une seule paire : les points repérés par $\dfrac{\pi}{2}$ et $\dfrac{3\pi}{2}$, où il fait ~26~ °C.**

   c. **Oui.** Si ~T~ est constante, par exemple égale à ~25~, toutes les paires de points opposés conviennent.

3.
   a. Quand ~x~ tend vers $\pi$ par valeurs inférieures, ~T(x)~ vaut ~20~, donc tend vers ~20~. Or $T(\pi)=30$. **La fonction ~T~ n'est pas continue en $\pi$.**
   b. Si $0\leqslant x<\pi$, alors $\pi\leqslant x+\pi<2\pi$, donc ~g(x)=30-20=10~. De plus, $g(\pi)=T(2\pi)-T(\pi)=20-30=-10$. La fonction ~g~ ne s'annule jamais : **il n'y a pas deux points opposés à la même température**.

      Ce n'est pas une contradiction : la démonstration de la question 1) c) utilise la continuité de ~T~, et ici ~T~ n'est pas continue. Le nombre ~0~ est bien compris entre ~g(0)=10~ et $g(\pi)=-10$, mais ~g~ saute de ~10~ à ~-10~ sans passer par ~0~.

4.
   a. Quand on ajoute $2\pi$ à l'angle, on fait un tour complet et **on revient au même point de l'équateur** : c'est donc la même température.
   b. On écrit les quatre différences :

      $$\begin{align*} q(0) &= T\left(\dfrac{\pi}{2}\right)-T(0) \\ q\left(\dfrac{\pi}{2}\right) &= T(\pi)-T\left(\dfrac{\pi}{2}\right) \\ q(\pi) &= T\left(\dfrac{3\pi}{2}\right)-T(\pi) \\ q\left(\dfrac{3\pi}{2}\right) &= T(2\pi)-T\left(\dfrac{3\pi}{2}\right) \end{align*}$$

      Quand on additionne, les termes se compensent : il reste $T(2\pi)-T(0)$, qui vaut ~0~. **La somme des quatre nombres est nulle.**

   c. **Non.** La somme de quatre nombres strictement positifs est strictement positive, et celle de quatre nombres strictement négatifs est strictement négative. Or cette somme est nulle.
   d. La fonction ~q~ est continue sur $\mathbb{R}$, comme différence de fonctions continues. Il y a deux cas.

      **L'un des quatre nombres est nul.** Alors ~q~ s'annule en l'un des réels ~0~, $\dfrac{\pi}{2}$, $\pi$, $\dfrac{3\pi}{2}$.

      **Aucun n'est nul.** Ils ne sont pas tous du même signe, donc l'un est strictement négatif et un autre strictement positif. Entre les deux réels correspondants, ~q~ est continue et ~0~ est une valeur intermédiaire. D'après le théorème des valeurs intermédiaires, ~q~ s'annule.

      Dans les deux cas, il existe un réel ~s~ tel que ~q(s)=0~, c'est-à-dire $T\left(s+\dfrac{\pi}{2}\right)=T(s)$. **Les points repérés par ~s~ et $s+\dfrac{\pi}{2}$ sont séparés d'un quart de tour et il y fait la même température.**

      **Remarque.** La même preuve fonctionne pour un tiers de tour, avec trois nombres dont la somme est nulle. Elle fonctionne aussi pour la pression, et sur tout cercle tracé autour de la Terre.
