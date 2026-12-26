Un triangle se forme quand aucun morceau n'est trop long. Toute la question est de savoir comment les points de cassure sont choisis.

1.
   a. Pour des cassures à ~0.2~ et à ~0.6~, les morceaux mesurent ~0.2~, ~0.4~ et ~0.4~. Le plus long est plus court que la somme des deux autres : $0.4<0.2+0.4$. **Ils forment un triangle.** Pour des cassures à ~0.1~ et à ~0.3~, les morceaux mesurent ~0.1~, ~0.2~ et ~0.7~. Comme $0.7>0.1+0.2$, **ils ne forment pas un triangle.**
   b. On note ~m~ la longueur du plus long morceau. La somme des trois longueurs est ~1~, donc la somme des deux autres est ~1-m~. Les morceaux forment un triangle si et seulement si ~m<1-m~, c'est-à-dire ~2m<1~, soit ~m<0.5~. Dire que le plus long mesure moins de ~0.5~, c'est dire que tous mesurent moins de ~0.5~. **La condition est démontrée.**

2.
   a. De gauche à droite, les morceaux mesurent ~X~, ~Y-X~ et ~1-Y~. Chacun doit mesurer moins de $\dfrac{1}{2}$ :

      $$\begin{align*} X &< \dfrac{1}{2} \\ Y-X &< \dfrac{1}{2} \\ 1-Y &< \dfrac{1}{2} \end{align*}$$

      **Les conditions sont donc $X<\dfrac{1}{2}$, $Y<X+\dfrac{1}{2}$ et $Y>\dfrac{1}{2}$.**

   b. Pour ~X<Y~, le point ~M~ doit être à gauche de la droite d'équation $x=\dfrac{1}{2}$, au-dessus de celle d'équation $y=\dfrac{1}{2}$ et au-dessous de celle d'équation $y=x+\dfrac{1}{2}$. On obtient le triangle bleu. Pour ~Y<X~, les deux cassures échangent leurs rôles : on obtient le triangle orange, symétrique du premier par rapport à la droite d'équation ~y=x~.

      ```figure
      fenetre: -0.17 ; 1.12 ; -0.19 ; 1.12
      taille: moyenne
      description: Le carré de côté 1 et sa diagonale en tirets. Au-dessus de la diagonale, un triangle bleu de sommets (0 ; 0.5), (0.5 ; 0.5) et (0.5 ; 1). Au-dessous, son symétrique en orange, de sommets (0.5 ; 0), (0.5 ; 0.5) et (1 ; 0.5).
      ---
      polygone(point(0, 0.5, visible=faux), point(0.5, 0.5, visible=faux), point(0.5, 1, visible=faux), couleur="bleu", remplissage="bleu", opacite_fond=0.3)
      polygone(point(0.5, 0, visible=faux), point(0.5, 0.5, visible=faux), point(1, 0.5, visible=faux), couleur="orange", remplissage="orange", opacite_fond=0.3)
      segment(point(0, 0, visible=faux), point(1, 1, visible=faux), couleur="noir", trait="tirets")
      polygone(point(0, 0, visible=faux), point(1, 0, visible=faux), point(1, 1, visible=faux), point(0, 1, visible=faux), couleur="noir", epaisseur=2)
      texte(0, -0.06, "0", couleur="noir")
      texte(0.5, -0.06, "0.5", couleur="noir")
      texte(1, -0.06, "1", couleur="noir")
      texte(-0.08, 0.5, "0.5", couleur="noir")
      texte(-0.08, 1, "1", couleur="noir")
      texte(0.18, 0.85, "X < Y", couleur="bleu")
      texte(0.82, 0.15, "Y < X", couleur="orange")
      texte(0.5, -0.14, "X", couleur="noir")
      texte(0, 1.07, "Y", couleur="noir")
      ```

   c. Chaque triangle est rectangle isocèle, et les côtés de l'angle droit mesurent $\dfrac{1}{2}$. L'aire du carré est ~1~. La probabilité est donc :

      $$2\times\dfrac{1}{2}\times\dfrac{1}{2}\times\dfrac{1}{2}=2\times\dfrac{1}{8}=\dfrac{1}{4}$$

      **Avec deux cassures au hasard, on forme un triangle une fois sur quatre.**

3.
   a. Les deux morceaux mesurent ~X~ et ~1-X~. Le plus long mesure au plus ~t~ quand les deux mesurent au plus ~t~ : $X\leqslant t$ et $1-X\leqslant t$, c'est-à-dire $X\geqslant 1-t$. **Donc $L\leqslant t$ équivaut à $1-t\leqslant X\leqslant t$.** Comme ~X~ est uniforme sur $[0\,;1]$, la probabilité est la longueur de cet intervalle :

      $$P(L\leqslant t)=t-(1-t)=2t-1$$

   b. Le plus long morceau mesure toujours entre $\dfrac{1}{2}$ et ~1~. De plus :

      $$P(L\leqslant t)=2t-1=\dfrac{t-\frac{1}{2}}{1-\frac{1}{2}}$$

      C'est la fonction de répartition de la loi uniforme sur $\left[\dfrac{1}{2}\,;1\right]$. **~L~ suit donc cette loi.** Sa densité est la dérivée de $t\mapsto 2t-1$ : **$f(t)=2$**. Son espérance est le milieu de l'intervalle :

      $$E(L)=\dfrac{1}{2}\left(\dfrac{1}{2}+1\right)=\dfrac{3}{4}$$

      **Le plus long des deux morceaux mesure en moyenne ~0.75~ m.**

4.
   a. Les trois morceaux mesurent ~C~, ~t-C~ et ~1-t~. Comme $t>\dfrac{1}{2}$, le dernier mesure déjà moins de $\dfrac{1}{2}$. Il reste deux conditions : $C<\dfrac{1}{2}$ et $t-C<\dfrac{1}{2}$, c'est-à-dire $C>t-\dfrac{1}{2}$. **On forme donc un triangle si et seulement si $t-\dfrac{1}{2}<C<\dfrac{1}{2}$.**

      Comme $\dfrac{1}{2}<t<1$, cet intervalle est contenu dans $[0\,;t]$. Sa longueur est :

      $$\dfrac{1}{2}-\left(t-\dfrac{1}{2}\right)=1-t$$

      ~C~ suit la loi uniforme sur $[0\,;t]$ : on divise par ~t~. **Donc $q(t)=\dfrac{1-t}{t}$.**

   b. On calcule :

      $$\begin{align*} q(0.6) &= \dfrac{0.4}{0.6}=\dfrac{2}{3} \\ q(0.9) &= \dfrac{0.1}{0.9}=\dfrac{1}{9} \end{align*}$$

      **Si le bâton est d'abord cassé près du milieu, on a de bonnes chances de former un triangle. S'il est cassé près d'un bout, on en a très peu.**

5.
   a. Sur $\left[\dfrac{1}{2}\,;1\right]$, $f(t)=2$, et on écrit $\dfrac{1-t}{t}=\dfrac{1}{t}-1$ :

      $$\begin{align*} \displaystyle\int_{1/2}^1 \dfrac{1-t}{t}\times 2\,\mathrm{d}t &= \displaystyle\int_{1/2}^1\left(\dfrac{2}{t}-2\right)\,\mathrm{d}t \\ &= \left[2\ln(t)-2t\right]_{1/2}^1 \\ &= -2-\left(2\ln\left(\dfrac{1}{2}\right)-1\right) \\ &= -2+2\ln(2)+1 \\ &= 2\ln(2)-1 \end{align*}$$

      **La probabilité est $2\ln(2)-1\approx 0.3863$.**

   b. **La seconde façon donne environ ~39~ % de triangles, contre ~25~ % pour la première.** Avec deux cassures au hasard, les deux points peuvent tomber dans la même moitié du bâton. Il reste alors un morceau de plus de ~0.5~ m, et le triangle est impossible. En cassant toujours le plus long morceau, on évite souvent ce cas. **Dire « au hasard » ne suffit pas : il faut dire comment.**

6.
   a. Dans la première fonction, `a` et `b` sont les deux cassures rangées de gauche à droite, et `m` est la longueur du plus long morceau. Dans la seconde, `t * random()` imite la loi uniforme entre ~0~ et ~t~ ; le morceau de longueur ~1-t~ ne dépasse jamais ~0.5~.

      ```python
      from random import random

      def methode1():
          x = random()
          y = random()
          a = min(x, y)
          b = max(x, y)
          m = max(a, b - a, 1 - b)
          return m < 0.5

      def methode2():
          x = random()
          t = max(x, 1 - x)
          c = t * random()
          return c < 0.5 and t - c < 0.5
      ```

   b. On compte les triangles obtenus avec chaque méthode.

      ```python
      n = 100000
      triangles1 = 0
      triangles2 = 0
      for k in range(n):
          if methode1():
              triangles1 = triangles1 + 1
          if methode2():
              triangles2 = triangles2 + 1
      print(triangles1 / n)
      print(triangles2 / n)
      ```

      Les fréquences changent à chaque exécution. La première est presque toujours comprise entre ~0.244~ et ~0.256~, la seconde entre ~0.38~ et ~0.393~. **Elles sont en accord avec les probabilités ~0.25~ et ~0.3863~.**
