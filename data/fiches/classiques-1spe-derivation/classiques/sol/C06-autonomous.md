On remplace chaque courbe par sa tangente au point d'abscisse ~1~, puis on contrôle l'erreur par un calcul exact.

1. Pour ~x>0~, $f'(x)=\dfrac{1}{2\sqrt{x}}$, donc ~f(1)=1~ et $f'(1)=\dfrac{1}{2}$. Pour ~h~ proche de ~0~, ~f(1+h)~ est proche de ~f(1)+f'(1)h~, c'est-à-dire $\sqrt{1+h}\approx1+\dfrac{h}{2}$.

   Avec ~h=0.02~, **$\sqrt{1.02}\approx1.01$** ; avec ~h=-0.02~, **$\sqrt{0.98}\approx0.99$**.

   $\sqrt{50}=\sqrt{49}\times\sqrt{1+\dfrac{1}{49}}=7\sqrt{1+\dfrac{1}{49}}$, donc :

   $$\sqrt{50}\approx7\left(1+\dfrac{1}{98}\right)=7+\dfrac{1}{14}$$

   Donc **$\sqrt{50}\approx7.0714$**. De même, $\sqrt{26}=5\sqrt{1.04}\approx5\times1.02$, donc **$\sqrt{26}\approx5.1$**.

2. Soit ~h>=0~. On pose $A=1+\dfrac{h}{2}$ et $B=\sqrt{1+h}$. Comme ~A+B>0~, on peut écrire :

   $$\begin{align*} A-B &= \dfrac{A^2-B^2}{A+B} \\ &= \dfrac{1+h+\frac{h^2}{4}-(1+h)}{A+B} \\ &= \dfrac{h^2}{4(A+B)} \end{align*}$$

   Comme ~h>=0~, on a $A\geqslant1$ et $B\geqslant1$, donc $4(A+B)\geqslant8$. Le numérateur ~h^2~ est positif, d'où :

   $$0\leqslant1+\dfrac{h}{2}-\sqrt{1+h}\leqslant\dfrac{h^2}{8}$$

   - Pour $\sqrt{1.02}$, l'erreur est au plus $\dfrac{0.02^2}{8}$, soit **~0.00005~**.
   - Pour $\sqrt{50}$, on a multiplié par ~7~ : l'erreur est au plus $\dfrac{7}{8\times49^2}=\dfrac{1}{2744}$, donc **inférieure à ~0.0004~**.
   - Pour $\sqrt{26}$, on a multiplié par ~5~ : l'erreur est au plus $5\times\dfrac{0.04^2}{8}$, soit **~0.001~**.

   Pour ~h=3~, la formule donne ~2.5~ au lieu de $\sqrt{4}=2$ : elle n'est **pas utilisable**, car ~3~ n'est pas proche de ~0~.

3. Avec ~g(x)=x^3~, on a ~g'(x)=3x^2~, donc ~g(1)=1~ et ~g'(1)=3~ : pour ~h~ proche de ~0~, **$(1+h)^3\approx1+3h$**. En développant, ~(1+h)^3=1+3h+3h^2+h^3~ : l'écart exact est ~3h^2+h^3~.

   Avec $u(x)=\dfrac{1}{x}$, on a $u'(x)=-\dfrac{1}{x^2}$, donc ~u(1)=1~ et ~u'(1)=-1~ : pour ~h~ proche de ~0~, **$\dfrac{1}{1+h}\approx1-h$**. L'écart exact est :

   $$\begin{align*} \dfrac{1}{1+h}-(1-h) &= \dfrac{1-(1-h^2)}{1+h} \\ &= \dfrac{h^2}{1+h} \end{align*}$$

   On obtient $\dfrac{1}{1.02}\approx0.98$. Trois hausses de ~1~ % reviennent à multiplier par $1.01^3\approx1.03$ : la hausse totale est **d'environ ~3~ %** (exactement ~3.0301~ %, car ~1.01^3=1.030301~).

4. Soit ~t~ le taux, sous forme décimale. Alors $(1+t)^2=1.04$ avec ~1+t>0~, donc $1+t=\sqrt{1.04}\approx1.02$ : le taux est **d'environ ~2~ %**. La valeur exacte est $t=\sqrt{1.04}-1\approx0.0198$, soit **~1.98~ %** à ~0.01~ % près.
