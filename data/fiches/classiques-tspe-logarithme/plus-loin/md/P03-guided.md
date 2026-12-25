**La factorielle.** Pour tout entier $n\geqslant1$, on note ~n!~ (« factorielle ~n~ ») le produit des entiers de ~1~ à ~n~ :

$$n!=1\times2\times3\times\ldots\times n$$

Par exemple, $1!=1$, $3!=1\times2\times3=6$ et $10!=3628800$. Pour passer de ~n!~ à ~(n+1)!~, on multiplie par ~n+1~ :

$$(n+1)!=n!\times(n+1)$$

Ces nombres grandissent si vite qu'il devient pénible de les calculer. En 1730, le mathématicien écossais James Stirling publie une formule qui en donne une excellente valeur approchée, sans multiplier tous les entiers. Avec les notations actuelles, elle s'écrit :

$$S_n=\sqrt{2\pi n}\left(\dfrac{n}{e}\right)^n$$

**But de l'exercice.** Comprendre d'où vient cette formule, et montrer que le quotient $\dfrac{n!}{S_n}$ tend vers ~1~.

**L'idée.** Le logarithme transforme un produit en somme. On étudie donc $\ln(n!)$, auquel on enlève sa partie principale, $\left(n+\dfrac{1}{2}\right)\ln(n)-n$. On montre que ce qui reste, noté ~d_n~, a une limite.

**Rappels.** Une suite décroissante et minorée converge, et tous ses termes sont supérieurs ou égaux à sa limite. Tous les termes d'une suite croissante qui converge sont inférieurs ou égaux à sa limite.

1. **Ce qui reste.** Pour tout entier $n\geqslant1$, on pose :

   $$d_n=\ln(n!)-\left(n+\dfrac{1}{2}\right)\ln(n)+n$$

   a. Montrer que ~d_1=1~ et que $d_2=2-\dfrac{3}{2}\ln(2)$.
   b. Justifier que $\ln((n+1)!)=\ln(n!)+\ln(n+1)$. En déduire que :

      $$d_{n+1}=\ln(n!)-\left(n+\dfrac{1}{2}\right)\ln(n+1)+n+1$$

   c. Montrer que :

      $$d_n-d_{n+1}=\left(n+\dfrac{1}{2}\right)\ln\left(1+\dfrac{1}{n}\right)-1$$

2. **Une fonction auxiliaire.** Pour savoir si $d_n-d_{n+1}$ est petit, il faut une valeur approchée précise de $\ln(1+x)$. On la compare à $\dfrac{2x}{2+x}$. Pour tout $x\geqslant0$, on pose :

   $$g(x)=\ln(1+x)-\dfrac{2x}{2+x}$$

   a. Calculer ~g(0)~, puis montrer que, pour tout $x\geqslant0$ :

      $$g'(x)=\dfrac{x^2}{(1+x)(2+x)^2}$$

   b. En minorant ~1+x~ et ~2+x~, montrer que $0\leqslant g'(x)\leqslant\dfrac{x^2}{4}$ pour tout $x\geqslant0$.
   c. En déduire que $g(x)\geqslant0$ pour tout $x\geqslant0$.
   d. On pose $k(x)=\dfrac{x^3}{12}-g(x)$. Déterminer le signe de $k'(x)$, puis celui de ~k(x)~. En déduire que, pour tout $x\geqslant0$ :

      $$0\leqslant g(x)\leqslant\dfrac{x^3}{12}$$

3. **L'écart entre deux termes.** Soit ~n~ un entier, $n\geqslant1$. On pose $x=\dfrac{1}{n}$, de sorte que $0<x\leqslant1$.
   a. Montrer que $n+\dfrac{1}{2}=\dfrac{2+x}{2x}$. En déduire, avec la question 1) c), que :

      $$d_n-d_{n+1}=\dfrac{2+x}{2x}\times g(x)$$

   b. À l'aide de la question 2) d), montrer que :

      $$0\leqslant d_n-d_{n+1}\leqslant\dfrac{(2+x)x^2}{24}$$

      En utilisant $x\leqslant1$, en déduire que $0\leqslant d_n-d_{n+1}\leqslant\dfrac{1}{8n^2}$.
   c. Justifier que $n+1\leqslant2n$, puis que $\dfrac{1}{8n^2}\leqslant\dfrac{1}{4n(n+1)}$. Vérifier que $\dfrac{1}{n}-\dfrac{1}{n+1}=\dfrac{1}{n(n+1)}$ et conclure que :

      $$0\leqslant d_n-d_{n+1}\leqslant\dfrac{1}{4n}-\dfrac{1}{4(n+1)}$$

4. **La limite.** Pour tout entier $n\geqslant1$, on pose $c_n=d_n-\dfrac{1}{4n}$.
   a. À l'aide de la question 3) c), montrer que la suite ~(d_n)~ est décroissante et que la suite ~(c_n)~ est croissante.
   b. Calculer ~c_1~. En déduire que $d_n\geqslant\dfrac{3}{4}$ pour tout entier $n\geqslant1$, puis que la suite ~(d_n)~ converge. On note $\delta$ (« delta ») sa limite.
   c. Quelle est la limite de la suite ~(c_n)~ ? Justifier que, pour tout entier $n\geqslant1$ :

      $$d_n-\dfrac{1}{4n}\leqslant\delta\leqslant d_n$$

   d. À l'aide de $10!=3628800$, montrer que $0.902\leqslant\delta\leqslant0.928$.
5. **La formule.**
   a. Montrer que :

      $$d_n=\ln\left(\dfrac{n!}{\sqrt{n}\left(\dfrac{n}{e}\right)^n}\right)$$

   b. On pose $K=e^{\delta}$. En déduire que le quotient $\dfrac{n!}{\sqrt{n}\left(\dfrac{n}{e}\right)^n}$ tend vers ~K~. Montrer que $2.46\leqslant K\leqslant2.53$.
   c. On admet que $K=\sqrt{2\pi}$. Vérifier que cette valeur est compatible avec l'encadrement précédent, puis montrer que $\dfrac{n!}{S_n}$ tend vers ~1~.
   d. Montrer que $\dfrac{n!}{S_n}=e^{d_n-\delta}$. En déduire que :

      $$1\leqslant\dfrac{n!}{S_n}\leqslant e^{\frac{1}{4n}}$$

      Si on remplace ~100!~ par $S_{100}$, quelle erreur commet-on au plus, en pourcentage de $S_{100}$ ?
6. **Les chiffres de ~1000!~** Pour tout ~x>0~, on appelle **logarithme décimal** de ~x~ le nombre $\log(x)=\dfrac{\ln(x)}{\ln(10)}$. Il a les mêmes propriétés algébriques et le même sens de variation que $\ln$, et $\log(10^p)=p$ pour tout entier ~p~.

   Un entier ~A~ s'écrit avec ~N~ chiffres lorsque $10^{N-1}\leqslant A<10^N$, c'est-à-dire lorsque $N-1\leqslant\log(A)<N$. Par exemple, ~524~ a trois chiffres : $10^2\leqslant524<10^3$, et $\log(524)\approx2.72$.
   a. Montrer que :

      $$\log(S_{1000})=\dfrac{1}{2}\log(2000\pi)+1000(3-\log(e))$$

      En donner une valeur approchée à ~0.01~ près.
   b. À l'aide de la question 5) d), montrer que :

      $$0\leqslant\log(1000!)-\log(S_{1000})\leqslant\dfrac{1}{4000\ln(10)}$$

      En déduire le nombre de chiffres de ~1000!~.
   c. Vérifier avec Python. L'instruction `str(A)` donne l'écriture du nombre `A`, et `len` compte ses chiffres.

      ```python
      from math import factorial
      print(len(str(factorial(1000))))
      ```
