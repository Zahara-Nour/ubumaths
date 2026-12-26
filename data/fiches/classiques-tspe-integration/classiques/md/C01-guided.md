Au IIIe siècle av. J.-C., Archimède calcule, sans intégrale, l'aire comprise entre une parabole et une de ses cordes : il la compare à l'aire d'un triangle. Retrouvons son résultat avec une intégrale, puis avec sa méthode. Dans les questions 1) à 4), la parabole a pour équation $y=x^2$. Les aires sont en unités d'aire.

```courbe
x: -3 ; 3
y: -1 ; 6
grille: 1 ; 1
f(x) = x^2   bleu
g(x) = x+2   orange
aire: f ; g ; -1 ; 2
points: A(-1 ; 1), B(2 ; 4), C(0.5 ; 0.25)
taille: moyenne
description: La parabole d'équation y = x² et la droite (AB), où A(-1 ; 1) et B(2 ; 4) sont sur la parabole. Le domaine compris entre la corde [AB] et la parabole est coloré. C est le point de la parabole d'abscisse 1/2.
```

1. Un exemple. Sur la figure, ~A~ et ~B~ sont les points de la parabole d'abscisses ~-1~ et ~2~.
   a. Montrer que la droite $(AB)$ a pour équation $y=x+2$, et qu'elle est au-dessus de la parabole sur $[-1\,;2]$.
   b. Calculer l'aire du domaine coloré, compris entre la corde $[AB]$ et la parabole.
   c. Soit ~C~ le point de la parabole d'abscisse $\dfrac{1}{2}$. La verticale passant par ~C~ coupe $[AB]$ en ~D~. Calculer ~CD~, puis l'aire du triangle ~ABC~, coupé en deux par $[CD]$. Calculer le quotient des deux aires.
2. Le cas général. Les points ~A~ et ~B~ de la parabole ont maintenant pour abscisses ~a~ et ~b~, avec ~a<b~.
   a. Montrer que la droite $(AB)$ a pour équation $y=(a+b)x-ab$, puis que, pour tout réel ~x~ :

      $$(a+b)x-ab-x^2=(x-a)(b-x)$$

   b. En déduire que l'aire comprise entre la corde $[AB]$ et la parabole est $\dfrac{(b-a)^3}{6}$. On pourra écrire $b-x=(b-a)-(x-a)$.
3. Le théorème d'Archimède. Soit ~C~ le point de la parabole d'abscisse $c=\dfrac{a+b}{2}$.
   a. Montrer que la tangente à la parabole en ~C~ est parallèle à $(AB)$.
   b. Montrer que l'aire du triangle ~ABC~ est $\dfrac{(b-a)^3}{8}$. Conclure : par quel nombre faut-il multiplier l'aire du triangle pour obtenir celle de la question 2) b) ?
4. La méthode d'Archimède. On note ~T~ l'aire du triangle ~ABC~. Les cordes $[AC]$ et $[CB]$ délimitent avec la parabole deux nouveaux domaines. Dans chacun, on place un triangle de la même façon : son troisième sommet est le point de la parabole dont l'abscisse est au milieu. C'est l'étape 1. On recommence ensuite avec les quatre nouvelles cordes, et ainsi de suite.
   a. Montrer que les deux triangles de l'étape 1 ont ensemble pour aire $\dfrac{T}{4}$.
   b. En déduire l'aire totale $S_n$ des triangles, celui de départ compris, après ~n~ étapes, puis la limite de $S_n$.
   c. Montrer que l'aire qui reste à couvrir après ~n~ étapes est $\dfrac{(b-a)^3}{6}\times\dfrac{1}{4^{n+1}}$. Quelle est sa limite ?
5. Une arche de pont a la forme d'une parabole. Dans un repère d'unité ~1~ m, l'axe des abscisses représente le sol.
   a. L'arche a pour équation $y=8-0.08x^2$. Vérifier qu'elle a ~8~ m de haut et ~20~ m de large au sol. Calculer l'aire de l'ouverture, sous l'arche : valeur exacte, puis arrondi au centième.
   b. Une autre arche a pour hauteur ~h~ et va de $x=-r$ à $x=r$, avec ~h>0~ et ~r>0~. Son équation est $y=h-\dfrac{h}{r^2}x^2$. Montrer que l'aire sous l'arche vaut toujours les deux tiers de celle du rectangle de même largeur et de même hauteur.
