À chaque fois, on part de l'écart entre ~f(x)~ et la limite, et on le compare à la distance de ~x~ à ~a~. Cette comparaison dit quel $\delta$ répondre à une marge $\epsilon$ donnée.

1.
   a. Pour tout réel ~x~ :

      $$\begin{align*} |u(x)-5| &= |3x-6| \\ &= |3(x-2)| \\ &= 3|x-2| \end{align*}$$

   b. **La réponse $\delta=0.003$.** Si ~|x-2|<0.003~, alors :

      $$|u(x)-5|=3|x-2|<0.009$$

      Comme ~0.009<0.01~, l'exigence est respectée pour tous ces ~x~ : la réponse est **gagnante**.

      **La réponse $\delta=0.005$.** Le nombre ~2.004~ est à une distance ~0.004~ de ~2~, inférieure à ~0.005~. Pourtant :

      $$|u(2.004)-5|=3\times0.004=0.012$$

      Cet écart dépasse la marge ~0.01~ : la réponse est **perdante**. Un seul ~x~ qui ne convient pas suffit à la refuser.

   c. L'écart est le triple de la distance de ~x~ à ~2~ : on répond le tiers de la marge.

      Soit $\epsilon>0$. On pose $\delta=\dfrac{\epsilon}{3}$, qui est strictement positif. Si $|x-2|<\delta$, alors :

      $$|u(x)-5|=3|x-2|<3\delta=\epsilon$$

      Ce raisonnement vaut pour tout $\epsilon>0$ : **~u~ a pour limite ~5~ en ~2~**.

2.
   a. On factorise la différence de deux carrés, puis on utilise $|rt|=|r|\times|t|$ :

      $$\begin{align*} |x^2-9| &= |(x-3)(x+3)| \\ &= |x-3|\times|x+3| \end{align*}$$

   b. Si ~|x-3|<1~, alors ~2<x<4~. On ajoute ~3~ : ~5<x+3<7~. Donc ~x+3~ est positif et **~|x+3|<7~**.

   c. Soit ~x~ tel que $|x-3|<\delta$.

      Comme $\delta\leqslant1$, on a ~|x-3|<1~, donc ~|x+3|<7~ d'après la question b). On multiplie cette inégalité par ~|x-3|~, qui est positif ou nul :

      $$|x^2-9|\leqslant7|x-3|$$

      Comme $|x-3|<\delta$ et $\delta\leqslant\dfrac{\epsilon}{7}$ :

      $$|x^2-9|\leqslant7|x-3|<7\delta\leqslant\epsilon$$

      À toute marge $\epsilon>0$, on sait donc répondre par un $\delta>0$ : **~x^2~ a pour limite ~9~ quand ~x~ tend vers ~3~**.

   d. Une aire de ~9~ dm² correspond à un côté de ~3~ dm. La marge sur l'aire est $\epsilon=0.07$. On a :

      $$\dfrac{\epsilon}{7}=\dfrac{0.07}{7}=0.01$$

      Le plus petit des nombres ~1~ et ~0.01~ est $\delta=0.01$. Un côté égal à ~3~ dm à moins de ~0.01~ dm près garantit l'aire voulue. Or ~1~ dm vaut ~100~ mm : la précision cherchée est de ~1~ mm.

3.
   a. La fonction carré est strictement croissante sur $[0\,;+\infty[$. Pour $x\geqslant0$, $\sqrt{x}<0.1$ équivaut donc à ~x<0.1^2~, soit ~x<0.01~. Une réponse gagnante est **$\delta=0.01$**.

   b. Soit $\epsilon>0$. On pose $\delta=\epsilon^2$, qui est strictement positif. Soit ~x~ un nombre du domaine, différent de ~0~, tel que $|x-0|<\delta$. Alors $0<x<\epsilon^2$. La fonction racine carrée est strictement croissante sur $[0\,;+\infty[$, donc :

      $$\sqrt{x}<\sqrt{\epsilon^2}=\epsilon$$

      Comme $\sqrt{x}$ est positif, $|\sqrt{x}-0|<\epsilon$. Ainsi **$\sqrt{x}$ a pour limite ~0~ quand ~x~ tend vers ~0~**.

      Quand la marge est divisée par ~10~, la réponse $\delta=\epsilon^2$ est divisée par ~100~ : ici, $\delta$ n'est pas proportionnel à $\epsilon$.

4.
   a. On vérifie d'abord que la définition s'applique. Les nombres $-\dfrac{\delta}{2}$ et $\dfrac{\delta}{2}$ sont différents de ~0~ et à une distance $\dfrac{\delta}{2}$ de ~0~, strictement inférieure à $\delta$. La définition s'applique donc à chacun d'eux, avec $\epsilon=\dfrac{1}{2}$.

      - Le premier est négatif, donc son image par ~s~ est ~0~ : $|0-\ell|<\dfrac{1}{2}$, c'est-à-dire **$|\ell|<\dfrac{1}{2}$**.
      - Le second est positif, donc son image par ~s~ est ~1~ : **$|1-\ell|<\dfrac{1}{2}$**.

   b. D'après l'inégalité triangulaire :

      $$1=|\ell+(1-\ell)|\leqslant|\ell|+|1-\ell|$$

      Or, d'après la question a) :

      $$|\ell|+|1-\ell|<\dfrac{1}{2}+\dfrac{1}{2}=1$$

      On obtient ~1<1~, ce qui est impossible. L'hypothèse de départ est donc fausse : **la fonction ~s~ n'a pas de limite en ~0~**. Aussi près que l'on soit de ~0~, on trouve des images égales à ~0~ et d'autres égales à ~1~.

5.
   a. On vérifie d'abord que la marge est permise. Comme $\ell<\ell'$, le nombre $\epsilon=\dfrac{\ell'-\ell}{2}$ est bien strictement positif. Soit $\delta$ le plus petit des deux nombres $\delta_1$ et $\delta_2$ ; il est strictement positif.

      Le domaine contient des nombres différents de ~a~ aussi proches de ~a~ que l'on veut. Il contient donc un nombre $x\neq a$ tel que $|x-a|<\delta$. Pour ce nombre, $|x-a|<\delta_1$ et $|x-a|<\delta_2$. Les deux définitions donnent :

      $$|f(x)-\ell|<\epsilon$$

      $$|f(x)-\ell'|<\epsilon$$

   b. On écrit $\ell'-\ell=(\ell'-f(x))+(f(x)-\ell)$. D'après l'inégalité triangulaire :

      $$\begin{align*} \ell'-\ell &\leqslant |\ell'-f(x)|+|f(x)-\ell| \\ &< \epsilon+\epsilon \\ &= 2\epsilon \end{align*}$$

      Or $2\epsilon=\ell'-\ell$. On obtient $\ell'-\ell<\ell'-\ell$, ce qui est impossible. Une fonction **ne peut donc pas avoir deux limites différentes** en ~a~ : la limite, quand elle existe, est unique.

6.
   a. On regroupe les termes, puis on applique l'inégalité triangulaire avec $r=f(x)-\ell$ et $t=g(x)-m$ :

      $$\begin{align*} &|(f(x)+g(x))-(\ell+m)| \\ &= |(f(x)-\ell)+(g(x)-m)| \\ &\leqslant |f(x)-\ell|+|g(x)-m| \end{align*}$$

   b. Soit $\epsilon>0$. Le nombre $\dfrac{\epsilon}{2}$ est strictement positif : c'est une marge permise pour chaque fonction. Il existe donc $\delta_1>0$ et $\delta_2>0$ tels que, pour tout ~x~ du domaine différent de ~a~ :

      $$\text{si }|x-a|<\delta_1\text{, alors }|f(x)-\ell|<\dfrac{\epsilon}{2}$$

      $$\text{si }|x-a|<\delta_2\text{, alors }|g(x)-m|<\dfrac{\epsilon}{2}$$

      Soit $\delta$ le plus petit des deux nombres $\delta_1$ et $\delta_2$. Il est strictement positif. Pour tout ~x~ du domaine, différent de ~a~, tel que $|x-a|<\delta$, les deux inégalités sont vraies. D'après la question a) :

      $$\begin{align*} |(f(x)+g(x))-(\ell+m)| &< \dfrac{\epsilon}{2}+\dfrac{\epsilon}{2} \\ &= \epsilon \end{align*}$$

      Donc **~f+g~ a pour limite $\ell+m$ en ~a~**. C'est la règle de la limite d'une somme, démontrée.

7.
   a. Pour tout ~x>-3~ :

      $$\begin{align*} v(x)-2 &= \dfrac{2x+1-2(x+3)}{x+3} \\ &= \dfrac{2x+1-2x-6}{x+3} \\ &= -\dfrac{5}{x+3} \end{align*}$$

   b. Si ~x>0~, alors ~x+3>x>0~. Diviser ~5~ par un nombre plus grand donne un résultat plus petit :

      $$|v(x)-2|=\dfrac{5}{x+3}<\dfrac{5}{x}$$

   c. Soit $\epsilon>0$. On pose $A=\dfrac{5}{\epsilon}$, qui est strictement positif. Si ~x>A~, alors ~x>0~ et $x>\dfrac{5}{\epsilon}$. On multiplie par $\epsilon$, puis on divise par ~x~, tous deux strictement positifs : $\dfrac{5}{x}<\epsilon$. Avec la question b) :

      $$|v(x)-2|<\dfrac{5}{x}<\epsilon$$

      Donc **~v~ a pour limite ~2~ en $+\infty$** : la droite d'équation ~y=2~ est asymptote horizontale à sa courbe.

      Pour $\epsilon=0.001$, on obtient :

      $$A=\dfrac{5}{0.001}=5000$$

      Dès que ~x~ dépasse ~5000~, ~v(x)~ est à moins de ~0.001~ de ~2~.
