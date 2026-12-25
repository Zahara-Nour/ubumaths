La fréquence observée est la moyenne d'un échantillon : plus il est grand, plus sa variance est petite, et l'inégalité de Bienaymé-Tchebychev dit à quel point.

1.
   a. $X_i$ vaut ~1~ avec la probabilité ~p~ et ~0~ sinon, donc $E(X_i)=p$ et $V(X_i)=p-p^2=p(1-p)$. Par linéarité de l'espérance :

      $$E(F_n)=\dfrac{1}{n}\times np=p$$

      Les épreuves sont indépendantes, donc on peut additionner les variances :

      $$V(F_n)=\dfrac{1}{n^2}\times np(1-p)=\dfrac{p(1-p)}{n}$$

      **On obtient bien $E(F_n)=p$ et $V(F_n)=\dfrac{p(1-p)}{n}$.**
   b. On développe le carré :

      $$\begin{align*} \left(p-\dfrac{1}{2}\right)^2 &= p^2-p+\dfrac{1}{4} \\ &= \dfrac{1}{4}-p(1-p) \end{align*}$$

      Un carré est positif ou nul, donc $p(1-p)\leqslant\dfrac{1}{4}$. On divise par ~n~, qui est strictement positif. **Donc $V(F_n)\leqslant\dfrac{1}{4n}$, quelle que soit la valeur de ~p~.**

2.
   a. On applique l'inégalité de Bienaymé-Tchebychev à $F_n$, d'espérance ~p~ et de variance au plus $\dfrac{1}{4n}$, avec $\delta=0.03$ :

      $$\begin{align*} P(|F_n-p|\geqslant 0.03) &\leqslant \dfrac{V(F_n)}{0.03^2} \\ &\leqslant \dfrac{1}{4n\times0.0009} \\ &\leqslant \dfrac{1}{0.0036n} \end{align*}$$

   b. Il suffit que $\dfrac{1}{0.0036n}\leqslant 0.05$, c'est-à-dire :

      $$n\geqslant\dfrac{1}{0.0036\times0.05}\approx 5\,555.6$$

      **Il suffit d'interroger $5\,556$ personnes.**

3.
   a. De la même façon, avec $\delta$ à la place de ~0.03~ :

      $$P(|F_n-p|\geqslant\delta)\leqslant\dfrac{1}{4n\delta^2}$$

      Il suffit que $\dfrac{1}{4n\delta^2}\leqslant\alpha$. On multiplie par ~n~ et on divise par $\alpha$, tous deux strictement positifs : **il suffit que $n\geqslant\dfrac{1}{4\alpha\delta^2}$.**
   b. Si l'on remplace $\delta$ par $\dfrac{\delta}{2}$, alors $\delta^2$ est divisé par ~4~ : **une précision deux fois meilleure demande quatre fois plus de personnes**. Si l'on remplace $\alpha$ par $\dfrac{\alpha}{2}$, **un risque deux fois plus petit demande deux fois plus de personnes**.

      Pour $\delta=0.015$ et $\alpha=0.05$ :

      $$\dfrac{1}{4\times0.05\times0.015^2}\approx 22\,222.2$$

      **Il suffit d'interroger $22\,223$ personnes.**
   c. **Non** : la taille de la population n'apparaît pas dans la formule. Tant que la population est très grande devant ~n~, il suffit d'interroger autant de monde pour une grande ville que pour un pays entier.

4.
   a. On répète ~n~ fois la même épreuve, « interroger une personne », de façon indépendante, et ~S~ compte les succès, « la personne est favorable », de probabilité ~0.5~. **Donc ~S~ suit la loi $\mathcal{B}(n\,;0.5)$.**

      Pour $n=1\,000$, on a $F_n=\dfrac{S}{1\,000}$. Dire que $|F_n-0.5|\geqslant 0.03$, c'est dire que $F_n\leqslant 0.47$ ou que $F_n\geqslant 0.53$, donc que $S\leqslant 470$ ou que $S\geqslant 530$. Ces deux évènements sont incompatibles : **on additionne leurs probabilités, ce qui donne l'égalité demandée.**
   b. On multiplie les deux membres par ~2n~, qui est strictement positif : la condition devient $|2k-n|\geqslant 0.06n$. On multiplie encore par ~100~ : **elle équivaut à $100\times|2k-n|\geqslant 6n$.**

      De plus, $P(S=k)=\binom{n}{k}\times0.5^n=\dfrac{\binom{n}{k}}{2^n}$. On additionne les coefficients binomiaux, puis on divise une seule fois par $2^n$ :

      ```python
      from math import comb

      def risque(n):
          s = 0
          for k in range(n + 1):
              if 100 * abs(2*k - n) >= 6 * n:
                  s = s + comb(n, k)
          return s / 2**n
      ```

   c. On appelle la fonction pour les deux tailles :

      ```python
      print(round(risque(1000), 4))
      print(round(risque(1100), 5))
      ```

      Le programme affiche `0.062`, puis `0.04997`. Pour $1\,000$ personnes, l'inégalité de la question 2) a) dit seulement que le risque est d'au plus $\dfrac{1}{3.6}\approx 0.278$. Il est en réalité d'environ ~0.062~, et il passe sous ~0.05~ avec $1\,100$ personnes, au lieu de $5\,556$.

      **Les instituts ne sont pas imprudents : avec environ $1\,100$ personnes choisies au hasard, la précision est de ~3~ points avec un risque de ~5~ %.** L'inégalité de Bienaymé-Tchebychev donne une condition suffisante, valable pour toutes les lois, mais pas la plus petite taille possible.

5.
   a. $F_n$ est la moyenne d'un échantillon d'une loi d'espérance ~0.43~. **D'après la loi des grands nombres, elle se rapproche de ~0.43~**, et non de la proportion dans tout le pays. Plus précisément, la probabilité qu'elle s'écarte de ~0.43~ de plus d'une distance fixée tend vers ~0~.
   b. On applique l'inégalité de Bienaymé-Tchebychev à $F_n$, d'espérance ~0.43~ et de variance au plus $\dfrac{1}{4n}$, avec $\delta=0.01$ :

      $$\begin{align*} P(|F_n-0.43|\geqslant 0.01) &\leqslant \dfrac{1}{4\times2\,000\,000\times0.01^2} \\ &\leqslant \dfrac{1}{800} \end{align*}$$

      Or $\dfrac{1}{800}=0.00125$. **Il est presque certain que le sondage donne entre ~42~ % et ~44~ %, donc qu'il annonce la défaite de Roosevelt.** Interroger plus de monde n'y change rien : si l'échantillon est mal choisi, plus il est grand, plus on est sûr de se tromper.
