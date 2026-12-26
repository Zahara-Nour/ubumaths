On remplace la courbe par sa tangente au point d'abscisse ~1~ : le calcul devient très simple, et l'erreur se contrôle avec la quantité conjuguée.

1.
   a. $f(1)=\sqrt{1}=1$. Pour ~x>0~, $f'(x)=\dfrac{1}{2\sqrt{x}}$, donc $f'(1)=\dfrac{1}{2}$.
   b. Pour ~h~ proche de ~0~, ~f(1+h)~ est proche de ~f(1)+f'(1)h~, c'est-à-dire $\sqrt{1+h}\approx1+\dfrac{h}{2}$.
   c. Avec ~h=0.02~ : $\sqrt{1.02}\approx1+0.01$, soit **$\sqrt{1.02}\approx1.01$**. Avec ~h=-0.02~ : $\sqrt{0.98}\approx1-0.01$, soit **$\sqrt{0.98}\approx0.99$**.

2.
   a. $\left(1+\dfrac{h}{2}\right)^2=1+h+\dfrac{h^2}{4}$. Comme $\dfrac{h^2}{4}\geqslant0$, on a $\left(1+\dfrac{h}{2}\right)^2\geqslant1+h$. Les nombres $1+\dfrac{h}{2}$ et ~1+h~ sont positifs et la fonction racine carrée est croissante, donc $1+\dfrac{h}{2}\geqslant\sqrt{1+h}$.
   b. On utilise $(A-B)(A+B)=A^2-B^2$ avec $A=1+\dfrac{h}{2}$ et $B=\sqrt{1+h}$. La somme ~A+B~ est strictement positive, donc :

      $$\begin{align*} d &= \dfrac{(A-B)(A+B)}{A+B} \\ &= \dfrac{\left(1+\frac{h}{2}\right)^2-(1+h)}{1+\frac{h}{2}+\sqrt{1+h}} \\ &= \dfrac{\frac{h^2}{4}}{1+\frac{h}{2}+\sqrt{1+h}} \\ &= \dfrac{h^2}{4\left(1+\frac{h}{2}+\sqrt{1+h}\right)} \end{align*}$$

   c. Comme ~h>=0~, on a $1+\dfrac{h}{2}\geqslant1$ et $\sqrt{1+h}\geqslant1$, donc leur somme est supérieure ou égale à ~2~. Le dénominateur de ~d~ est donc supérieur ou égal à ~8~, et le numérateur ~h^2~ est positif. Ainsi **$0\leqslant d\leqslant\dfrac{h^2}{8}$**.
   d. Avec ~h=0.02~ : $\dfrac{h^2}{8}=\dfrac{0.0004}{8}=0.00005$. La valeur ~1.01~ dépasse $\sqrt{1.02}$ de **~0.00005~ au plus**.

3.
   a. $50=49\left(1+\dfrac{1}{49}\right)$, donc $\sqrt{50}=\sqrt{49}\times\sqrt{1+\dfrac{1}{49}}=7\sqrt{1+\dfrac{1}{49}}$. La formule avec $h=\dfrac{1}{49}$ donne :

      $$\sqrt{50}\approx7\left(1+\dfrac{1}{98}\right)=7+\dfrac{1}{14}$$

      Donc **$\sqrt{50}\approx7.0714$**. L'erreur sur $\sqrt{1+\dfrac{1}{49}}$ est au plus $\dfrac{1}{8}\times\left(\dfrac{1}{49}\right)^2$. On a multiplié par ~7~, donc l'erreur sur $\sqrt{50}$ est au plus :

      $$7\times\dfrac{1}{8\times49^2}=\dfrac{1}{8\times343}=\dfrac{1}{2744}$$

      L'erreur est donc **inférieure à ~0.0004~**.

   b. $\sqrt{26}=\sqrt{25}\times\sqrt{1.04}=5\sqrt{1.04}$. Avec ~h=0.04~ : $\sqrt{26}\approx5\times1.02$, soit **$\sqrt{26}\approx5.1$**. L'erreur est au plus $5\times\dfrac{0.04^2}{8}=5\times0.0002$, soit **~0.001~**.
   c. Pour ~h=3~, la formule donne $1+\dfrac{3}{2}=2.5$, alors que $\sqrt{1+3}=\sqrt{4}=2$. L'erreur est ~0.5~ : c'est énorme. Le nombre ~3~ n'est pas proche de ~0~ ; loin du point d'abscisse ~1~, la courbe s'est écartée de sa tangente. **La formule ne sert que pour ~h~ petit.**

4.
   a. ~g'(x)=3x^2~, donc ~g(1)=1~ et ~g'(1)=3~. Pour ~h~ proche de ~0~, ~g(1+h)~ est proche de ~g(1)+g'(1)h~, c'est-à-dire **$(1+h)^3\approx1+3h$**.
   b. On utilise la fonction ~u~ définie par $u(x)=\dfrac{1}{x}$. On a $u'(x)=-\dfrac{1}{x^2}$, donc ~u(1)=1~ et ~u'(1)=-1~. Ainsi, pour ~h~ proche de ~0~, **$\dfrac{1}{1+h}\approx1-h$**. Avec ~h=0.02~ : $\dfrac{1}{1.02}\approx0.98$.
   c. On développe :

      $$\begin{align*} (1+h)^3 &= (1+h)(1+2h+h^2) \\ &= 1+3h+3h^2+h^3 \end{align*}$$

      Donc $(1+h)^3-(1+3h)=3h^2+h^3$. Pour l'autre écart :

      $$\begin{align*} \dfrac{1}{1+h}-(1-h) &= \dfrac{1-(1-h)(1+h)}{1+h} \\ &= \dfrac{1-(1-h^2)}{1+h} \\ &= \dfrac{h^2}{1+h} \end{align*}$$

      Ces deux écarts contiennent le facteur ~h^2~. Or, quand ~h~ est proche de ~0~, ~h^2~ est bien plus petit que ~h~ : pour ~h=0.01~, ~h^2=0.0001~.

5.
   a. Augmenter de ~1~ %, c'est multiplier par ~1.01~. Trois hausses reviennent à multiplier par $1.01^3\approx1+3\times0.01$ : la hausse totale est **d'environ ~3~ %**. La valeur exacte est ~1.01^3=1.030301~, soit une hausse de ~3.0301~ %.
   b. On écrit le taux ~t~ sous forme décimale. Alors $(1+t)^2=1.04$ avec ~1+t>0~, donc $1+t=\sqrt{1.04}$. De tête, $\sqrt{1.04}\approx1.02$ : le taux est **d'environ ~2~ %**. La valeur exacte est $t=\sqrt{1.04}-1\approx0.0198$, soit **~1.98~ %** à ~0.01~ % près.
