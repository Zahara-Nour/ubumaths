Le nombre entre parenthèses se rapproche de ~1~, mais l'exposant grandit en même temps. Le logarithme transforme la puissance en produit, et montre lequel des deux effets l'emporte : aucun, ils s'équilibrent.

1.
   a. On obtient :

      | $n$ | $1$ | $10$ | $100$ | $1000$ |
      | --- | --- | --- | --- | --- |
      | $\left(1+\dfrac{1}{n}\right)^n$ | $2$ | $2.5937$ | $2.7048$ | $2.7169$ |

      Les valeurs augmentent et s'éloignent de ~1~ : **la réponse de l'élève semble fausse**.

   b. Pour chaque ~n~, le nombre $1+\dfrac{1}{n}$ est strictement supérieur à ~1~. **L'élève remplace la parenthèse par sa limite ~1~, mais garde ~n~ dans l'exposant** : les deux ~n~ doivent tendre vers $+\infty$ en même temps. La parenthèse n'est jamais égale à ~1~, et on la multiplie par elle-même de plus en plus de fois : « $1^{+\infty}$ » est une forme indéterminée.

2.
   a. Quand ~h~ tend vers ~0~, $\ln(1+h)$ tend vers $\ln(1)=0$ : c'est la forme indéterminée **« $\dfrac{0}{0}$ »**.

   b. Comme $\ln(1)=0$ :

      $$\dfrac{\ln(1+h)}{h}=\dfrac{\ln(1+h)-\ln(1)}{h}$$

      C'est le taux de variation de $\ln$ entre ~1~ et ~1+h~. La fonction $\ln$ est dérivable en ~1~, donc ce taux tend vers son nombre dérivé en ~1~, qui est $\dfrac{1}{1}=1$. **La limite est ~1~.**

3.
   a. Comme ~n>0~, on peut diviser ~n>-x~ par ~n~ : $1>-\dfrac{x}{n}$, donc **$1+\dfrac{x}{n}>0$**.

   b. On utilise $\ln(a^n)=n\ln(a)$. Comme $h=\dfrac{x}{n}$ et $h\neq0$, on a $n=\dfrac{x}{h}$. Donc :

      $$\begin{align*} \ln\left(\left(1+\dfrac{x}{n}\right)^n\right) &= n\ln(1+h) \\ &= \dfrac{x}{h}\times\ln(1+h) \\ &= x\times\dfrac{\ln(1+h)}{h} \end{align*}$$

   c. Quand ~n~ tend vers $+\infty$, $h=\dfrac{x}{n}$ tend vers ~0~. D'après la question 2) et par composition, $\dfrac{\ln(1+h)}{h}$ tend vers ~1~. Donc $\ln\left(\left(1+\dfrac{x}{n}\right)^n\right)$ tend vers ~x~.

      On revient au nombre lui-même avec l'exponentielle, car $a=e^{\ln(a)}$ pour ~a>0~. La fonction exponentielle est continue en ~x~, donc :

      $$\lim\limits_{n \to +\infty} \left(1+\dfrac{x}{n}\right)^n=e^x$$

      Pour ~x=0~, la suite est constante, égale à $1^n=1$, et $e^0=1$ : **le résultat reste vrai**. Pour ~x=1~, **la limite de $\left(1+\dfrac{1}{n}\right)^n$ est ~e~**, environ ~2.718~.

4.
   a. Pour $h\geqslant0$, les deux fonctions sont dérivables. D'abord :

      $$f'(h)=1-\dfrac{1}{1+h}=\dfrac{h}{1+h}$$

      Cette dérivée est positive ou nulle : ~f~ est croissante sur $[0\,;+\infty[$. Comme ~f(0)=0~, on a $f(h)\geqslant0$, donc $\ln(1+h)\leqslant h$.

      Ensuite :

      $$\begin{align*} g'(h) &= \dfrac{1}{1+h}-1+h \\ &= \dfrac{1+(h-1)(h+1)}{1+h} \\ &= \dfrac{h^2}{1+h} \end{align*}$$

      Cette dérivée est positive ou nulle : ~g~ est croissante sur $[0\,;+\infty[$. Comme ~g(0)=0~, on a $g(h)\geqslant0$, donc $\ln(1+h)\geqslant h-\dfrac{h^2}{2}$. **L'encadrement est démontré.**

   b. Avec $h=\dfrac{1}{n}$ :

      $$\dfrac{1}{n}-\dfrac{1}{2n^2}\leqslant\ln\left(1+\dfrac{1}{n}\right)\leqslant\dfrac{1}{n}$$

      On multiplie par ~n~, qui est positif :

      $$1-\dfrac{1}{2n}\leqslant n\ln\left(1+\dfrac{1}{n}\right)\leqslant1$$

      Le nombre du milieu est bien $\ln\left(\left(1+\dfrac{1}{n}\right)^n\right)$.

   c. On note $a=\left(1+\dfrac{1}{n}\right)^n$. La fonction exponentielle est croissante, donc :

      $$e^{1-\frac{1}{2n}}\leqslant a\leqslant e$$

      Le rappel, avec $t=-\dfrac{1}{2n}$, donne $e^{-\frac{1}{2n}}\geqslant1-\dfrac{1}{2n}$. On multiplie par ~e~ :

      $$a\geqslant e\left(1-\dfrac{1}{2n}\right)=e-\dfrac{e}{2n}$$

      Donc $e-\dfrac{e}{2n}\leqslant a\leqslant e$, c'est-à-dire **$0\leqslant e-a\leqslant\dfrac{e}{2n}$**.

   d. Il suffit que $\dfrac{e}{2n}\leqslant10^{-6}$, c'est-à-dire $n\geqslant\dfrac{e\times10^6}{2}$. Or $\dfrac{e\times10^6}{2}\approx1359140.9$. **L'entier ~n=1359141~ convient**, et tous les suivants aussi. La suite converge lentement : on multiplie plus d'un million de facteurs pour cette précision.

5.
   a. D'après la question 4) c), $\left(1+\dfrac{1}{n}\right)^n\leqslant e$ pour tout ~n~. Or ~e<2.72~, donc **ce nombre ne peut pas valoir ~3.035~** : l'erreur vient de la machine. La vraie valeur est égale à ~e~ à $2\times10^{-15}$ près.

   b. Le nombre $1+10^{-16}$ s'écrit ~1~, puis une virgule, ~15~ zéros et un ~1~ : il faut ~17~ chiffres. Python n'en garde qu'environ ~16~ : **il arrondit $1+10^{-16}$ à ~1~**, puis calcule $1^{10^{16}}=1$. C'est ici, et seulement ici, que « ~1~ à la puissance ~n~ » vaut ~1~.

   c. Avec $n=10^{15}$, Python calcule en réalité $\left(1+\dfrac{1.11}{n}\right)^n$. D'après la question 3), avec ~x=1.11~, ce nombre est proche de $e^{1.11}\approx3.03$. **Une petite erreur d'arrondi, amplifiée par un exposant énorme, donne un résultat très faux.**

6.
   a. La probabilité de perdre une partie est $1-\dfrac{1}{n}$. Les ~n~ parties sont indépendantes, donc on multiplie les probabilités : **la probabilité de n'en gagner aucune est $\left(1-\dfrac{1}{n}\right)^n$**.

      C'est la question 3) avec ~x=-1~ : **la limite est $e^{-1}=\dfrac{1}{e}\approx0.368$**.

   b. L'évènement contraire de « gagner au moins une fois » est « ne jamais gagner ». Pour ~n=100~ :

      $$1-0.99^{100}\approx1-0.366=0.634$$

      Il a **environ ~63~ % de chances de gagner au moins une fois**, pas ~100~ %. C'est très proche de $1-\dfrac{1}{e}\approx0.632$.
