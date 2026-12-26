L'intégrale donne l'aire en quelques lignes. Archimède, lui, remplit le domaine avec des triangles de plus en plus petits.

1.
   a. On a $A(-1\,;1)$ et $B(2\,;4)$. Pour ~x=-1~, ~x+2=1~ ; pour ~x=2~, ~x+2=4~. **La droite d'équation $y=x+2$ passe par ~A~ et ~B~ : c'est $(AB)$.**

      De plus, $x+2-x^2=(x+1)(2-x)$. Sur $[-1\,;2]$, les deux facteurs sont positifs : **$(AB)$ est au-dessus de la parabole**.
   b. L'aire est donc l'intégrale de la différence, une fonction continue :

      $$\displaystyle\int_{-1}^{2}(x+2-x^2)\,\mathrm{d}x=\left[\dfrac{x^2}{2}+2x-\dfrac{x^3}{3}\right]_{-1}^{2}$$

      Ce crochet vaut $\dfrac{10}{3}-\left(-\dfrac{7}{6}\right)=\dfrac{9}{2}$.

      **L'aire du domaine coloré est $\dfrac{9}{2}$ unités d'aire.**
   c. On a $C\left(\dfrac{1}{2}\,;\dfrac{1}{4}\right)$ et $D\left(\dfrac{1}{2}\,;\dfrac{5}{2}\right)$, donc **$CD=\dfrac{5}{2}-\dfrac{1}{4}=\dfrac{9}{4}$**.

      Les triangles ~ACD~ et ~BCD~ ont la base commune $[CD]$, verticale. Leurs hauteurs sont horizontales : $\dfrac{1}{2}-(-1)=\dfrac{3}{2}$ et $2-\dfrac{1}{2}=\dfrac{3}{2}$. L'aire de ~ABC~ est donc :

      $$\dfrac{1}{2}\times\dfrac{9}{4}\times\left(\dfrac{3}{2}+\dfrac{3}{2}\right)=\dfrac{27}{8}$$

      Le quotient est $\dfrac{9}{2}\times\dfrac{8}{27}=\dfrac{4}{3}$. **L'aire du domaine est égale aux $\dfrac{4}{3}$ de celle du triangle.**

2.
   a. On a $A(a\,;a^2)$ et $B(b\,;b^2)$. Pour ~x=a~, $(a+b)a-ab=a^2$. Pour ~x=b~, $(a+b)b-ab=b^2$. **La droite d'équation $y=(a+b)x-ab$ passe par ~A~ et ~B~ : c'est $(AB)$.**

      On développe : $(x-a)(b-x)=bx-x^2-ab+ax$. **C'est bien $(a+b)x-ab-x^2$.**
   b. Sur $[a\,;b]$, on a $x-a\geqslant0$ et $b-x\geqslant0$ : la corde est au-dessus de la parabole. L'aire est donc l'intégrale de $(x-a)(b-x)$ de ~a~ à ~b~. Avec $b-x=(b-a)-(x-a)$ :

      $$(x-a)(b-x)=(b-a)(x-a)-(x-a)^2$$

      Une primitive de $x-a$ est $\dfrac{(x-a)^2}{2}$, et une primitive de $(x-a)^2$ est $\dfrac{(x-a)^3}{3}$ : on le vérifie en dérivant. L'aire est donc :

      $$\begin{align*} &\left[(b-a)\dfrac{(x-a)^2}{2}-\dfrac{(x-a)^3}{3}\right]_a^b \\ &= \dfrac{(b-a)^3}{2}-\dfrac{(b-a)^3}{3} \end{align*}$$

      **L'aire est $\dfrac{(b-a)^3}{6}$.** Avec ~a=-1~ et ~b=2~, on retrouve $\dfrac{27}{6}=\dfrac{9}{2}$.

3.
   a. La dérivée de $x^2$ est $2x$ : la tangente en ~C~ a pour coefficient directeur $2c=a+b$. C'est aussi celui de $(AB)$. **Les deux droites sont parallèles.**
   b. Soit ~D~ le point de $[AB]$ d'abscisse ~c~. D'après la question 2) a), $CD=(c-a)(b-c)$. Or ~c~ est le milieu : $c-a=b-c=\dfrac{b-a}{2}$. Donc $CD=\dfrac{(b-a)^2}{4}$.

      Comme à la question 1) c), $[CD]$ coupe ~ABC~ en deux triangles dont les hauteurs ont pour somme $(c-a)+(b-c)=b-a$. L'aire de ~ABC~ est :

      $$\dfrac{1}{2}\times\dfrac{(b-a)^2}{4}\times(b-a)=\dfrac{(b-a)^3}{8}$$

      Le quotient des aires est $\dfrac{(b-a)^3}{6}\times\dfrac{8}{(b-a)^3}=\dfrac{4}{3}$. **L'aire comprise entre la corde et la parabole est égale aux $\dfrac{4}{3}$ de celle du triangle ~ABC~ : c'est le théorème d'Archimède.**

4.
   a. La question 3) b) s'applique à toute corde : l'aire du triangle ne dépend que de l'écart entre les abscisses des extrémités. Pour $[AC]$ et pour $[CB]$, cet écart est $\dfrac{b-a}{2}$. Chacun des deux triangles a donc pour aire :

      $$\dfrac{1}{8}\left(\dfrac{b-a}{2}\right)^3=\dfrac{1}{8}\times\dfrac{(b-a)^3}{8}=\dfrac{T}{8}$$

      **Ensemble, ils ont pour aire $\dfrac{T}{4}$.**
   b. Ce calcul vaut pour chaque triangle : à l'étape suivante, il donne deux triangles dont l'aire totale est quatre fois plus petite que la sienne. L'aire ajoutée est donc $\dfrac{T}{4}$ à l'étape 1, $\dfrac{T}{4^2}$ à l'étape 2, et ainsi de suite jusqu'à $\dfrac{T}{4^n}$. C'est une somme de termes d'une suite géométrique de raison $\dfrac{1}{4}$ :

      $$\begin{align*} S_n &= T\left(1+\dfrac{1}{4}+\ldots+\dfrac{1}{4^n}\right) \\ &= T\times\dfrac{1-\frac{1}{4^{n+1}}}{1-\frac{1}{4}} \end{align*}$$

      **Donc $S_n=\dfrac{4}{3}T\left(1-\dfrac{1}{4^{n+1}}\right)$.** Comme $-1<\dfrac{1}{4}<1$, $\dfrac{1}{4^{n+1}}$ tend vers ~0~ : **$S_n$ tend vers $\dfrac{4}{3}T$**.
   c. D'après la question 3) b), l'aire à couvrir est $\dfrac{4}{3}T=\dfrac{(b-a)^3}{6}$. Il reste :

      $$\dfrac{4}{3}T-S_n=\dfrac{4}{3}T\times\dfrac{1}{4^{n+1}}$$

      **Il reste donc $\dfrac{(b-a)^3}{6}\times\dfrac{1}{4^{n+1}}$, qui tend vers ~0~** : les triangles finissent par remplir tout le domaine.

5.
   a. Le sommet est obtenu pour ~x=0~ : ~y=8~. De plus, $8-0.08x^2=0$ équivaut à $x^2=100$, soit $x=-10$ ou $x=10$. **L'arche a bien ~8~ m de haut et ~20~ m de large.** Entre ~-10~ et ~10~, $x^2\leqslant100$, donc $y\geqslant0$. L'aire est :

      $$\displaystyle\int_{-10}^{10}(8-0.08x^2)\,\mathrm{d}x=\left[8x-\dfrac{0.08x^3}{3}\right]_{-10}^{10}$$

      Ce crochet vaut $160-\dfrac{160}{3}=\dfrac{320}{3}$.

      **L'aire de l'ouverture est $\dfrac{320}{3}$ m², soit environ ~106.67~ m².**
   b. Entre $-r$ et ~r~, $x^2\leqslant r^2$, donc $y\geqslant0$. L'aire est :

      $$\displaystyle\int_{-r}^{r}\left(h-\dfrac{h}{r^2}x^2\right)\mathrm{d}x=\left[hx-\dfrac{hx^3}{3r^2}\right]_{-r}^{r}$$

      Ce crochet vaut $2hr-\dfrac{2hr}{3}=\dfrac{4hr}{3}$.

      Le rectangle a pour largeur $2r$ et pour hauteur ~h~ : son aire est $2hr$. Or $\dfrac{4hr}{3}=\dfrac{2}{3}\times2hr$. **L'aire sous l'arche est toujours égale aux deux tiers de celle du rectangle.** Pour l'arche de la question 5) a), $\dfrac{2}{3}\times20\times8=\dfrac{320}{3}$.
