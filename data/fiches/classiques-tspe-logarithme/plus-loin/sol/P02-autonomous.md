Le nombre entre parenthèses se rapproche de ~1~, mais l'exposant grandit en même temps. Le logarithme transforme la puissance en produit, ce qui permet de trouver la limite.

1. **L'erreur.** L'élève remplace la parenthèse par sa limite ~1~, mais garde ~n~ dans l'exposant. Or les deux ~n~ tendent vers $+\infty$ en même temps. La parenthèse est toujours strictement supérieure à ~1~, et on la multiplie par elle-même de plus en plus de fois : « $1^{+\infty}$ » est une **forme indéterminée**.

   **Une limite utile.** Pour ~h>-1~ et $h\neq0$, comme $\ln(1)=0$ :

   $$\dfrac{\ln(1+h)}{h}=\dfrac{\ln(1+h)-\ln(1)}{h}$$

   C'est le taux de variation de $\ln$ entre ~1~ et ~1+h~. La fonction $\ln$ est dérivable en ~1~, de nombre dérivé $\dfrac{1}{1}=1$. Donc **$\dfrac{\ln(1+h)}{h}$ tend vers ~1~ quand ~h~ tend vers ~0~**.

   **La limite cherchée.** Soit $x\neq0$ et ~n>-x~. Alors $\dfrac{x}{n}>-1$, donc $1+\dfrac{x}{n}>0$. On pose $h=\dfrac{x}{n}$, de sorte que $n=\dfrac{x}{h}$ :

   $$\begin{align*} \ln\left(\left(1+\dfrac{x}{n}\right)^n\right) &= n\ln(1+h) \\ &= x\times\dfrac{\ln(1+h)}{h} \end{align*}$$

   Quand ~n~ tend vers $+\infty$, ~h~ tend vers ~0~. Par composition, ce logarithme tend vers ~x~. La fonction exponentielle est continue en ~x~, donc :

   $$\lim\limits_{n \to +\infty} \left(1+\dfrac{x}{n}\right)^n=e^x$$

   Pour ~x=0~, la suite est constante, égale à ~1~, et $e^0=1$ : le résultat est encore vrai. En particulier, **$\left(1+\dfrac{1}{n}\right)^n$ tend vers ~e~**.

2. **L'encadrement de $\ln(1+h)$.** Sur $[0\,;+\infty[$, on pose $f(h)=h-\ln(1+h)$ et $g(h)=\ln(1+h)-h+\dfrac{h^2}{2}$. Alors :

   $$\begin{align*} f'(h) &= 1-\dfrac{1}{1+h}=\dfrac{h}{1+h} \\ g'(h) &= \dfrac{1}{1+h}-1+h=\dfrac{h^2}{1+h} \end{align*}$$

   Ces dérivées sont positives ou nulles : ~f~ et ~g~ sont croissantes. Comme ~f(0)=0~ et ~g(0)=0~, elles sont positives ou nulles sur $[0\,;+\infty[$. **L'encadrement est démontré.**

   **L'écart avec ~e~.** On note $a=\left(1+\dfrac{1}{n}\right)^n$, donc $\ln(a)=n\ln\left(1+\dfrac{1}{n}\right)$. On prend $h=\dfrac{1}{n}$ dans l'encadrement et on multiplie par ~n~, qui est positif :

   $$1-\dfrac{1}{2n}\leqslant\ln(a)\leqslant1$$

   La fonction exponentielle est croissante :

   $$e\times e^{-\frac{1}{2n}}\leqslant a\leqslant e$$

   Le rappel, avec $t=-\dfrac{1}{2n}$, donne $e^{-\frac{1}{2n}}\geqslant1-\dfrac{1}{2n}$. Donc $e-\dfrac{e}{2n}\leqslant a\leqslant e$, c'est-à-dire :

   $$0\leqslant e-a\leqslant\dfrac{e}{2n}$$

   **À $10^{-6}$ près.** Il suffit que $\dfrac{e}{2n}\leqslant10^{-6}$, c'est-à-dire $n\geqslant\dfrac{e\times10^6}{2}\approx1359140.9$. **L'entier ~n=1359141~ convient.**

3. L'évènement contraire de « gagner au moins une fois » est « ne jamais gagner ». La probabilité de perdre une partie est ~0.99~, et les parties sont indépendantes. La probabilité de gagner au moins une fois est donc :

   $$1-0.99^{100}\approx1-0.366=0.634$$

   **Le joueur a environ ~63~ % de chances de gagner au moins une fois** : il n'est pas sûr de gagner.

   Avec une chance sur ~n~ et ~n~ parties, cette probabilité est $1-\left(1-\dfrac{1}{n}\right)^n$. D'après la question 1), avec ~x=-1~, **elle tend vers $1-e^{-1}=1-\dfrac{1}{e}\approx0.632$** : elle reste proche de ~63~ %, même pour de très grandes valeurs de ~n~.
