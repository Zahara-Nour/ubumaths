Pour un noyau, on ne connaît que des probabilités ; pour un très grand nombre de noyaux, ces probabilités deviennent presque des certitudes.

1. Pour tout $t\geqslant 0$, $P(T>t)=\mathrm{e}^{-\lambda t}$. La demi-vie vérifie donc $\mathrm{e}^{-\lambda h}=\dfrac{1}{2}$, c'est-à-dire $\lambda h=\ln(2)$. Avec ~h=8~, **$\lambda=\dfrac{\ln(2)}{8}\approx 0.0866$** par jour. On en déduit :

   $$\begin{align*} P(T>t) &= \mathrm{e}^{-\ln(2)\times t/8} \\ &= \left(\mathrm{e}^{-\ln(2)}\right)^{t/8} \\ &= \left(\dfrac{1}{2}\right)^{t/8} \end{align*}$$

   La durée de vie moyenne est l'inverse du paramètre :

   $$E(T)=\dfrac{1}{\lambda}=\dfrac{8}{\ln(2)}\approx 11.5$$

   **Un noyau vit en moyenne environ ~11.5~ jours, plus que la demi-vie.** La probabilité de dépasser cette moyenne est :

   $$P\left(T>\dfrac{1}{\lambda}\right)=\mathrm{e}^{-1}\approx 0.3679$$

   Moins de la moitié des noyaux dépassent donc la moyenne : quelques durées très longues la tirent vers le haut.

2.
   a. **La phrase est fausse.** La loi exponentielle est sans mémoire, et $24+8=32$ :

      $$P_{T>24}(T>32)=P(T>8)=\dfrac{1}{2}$$

      Le noyau a exactement une chance sur deux de tenir ~8~ jours de plus, comme un noyau neuf : il ne vieillit pas.

   b. **La phrase est fausse.** Deux demi-vies font ~16~ jours, et :

      $$P(T>16)=\left(\dfrac{1}{2}\right)^2=\dfrac{1}{4}$$

      Il reste en moyenne un quart des noyaux.

   c. **La phrase est fausse.** On note ~R~ le nombre de noyaux intacts après ~8~ jours. Chaque noyau est intact avec la probabilité $\dfrac{1}{2}$, indépendamment des autres : ~R~ suit la loi binomiale de paramètres ~1000000~ et $\dfrac{1}{2}$. Son espérance est ~500000~ et son écart type :

      $$\sqrt{1000000\times\dfrac{1}{2}\times\dfrac{1}{2}}=\sqrt{250000}=500$$

      L'écart type ne représente que ~0.1~ % de l'espérance. S'écarter de ~1~ % de l'espérance, soit ~10~ écarts types, n'arrive pratiquement jamais. **On ne sait rien prévoir pour un noyau, mais presque tout pour l'échantillon : il restera environ ~500000~ noyaux.**

3. À l'instant ~t~, chaque noyau est intact avec la probabilité $\mathrm{e}^{-\lambda t}$. Le nombre de noyaux intacts suit une loi binomiale, d'espérance $N(t)=1000000\,\mathrm{e}^{-\lambda t}$. On dérive :

   $$\begin{align*} N'(t) &= 1000000\times(-\lambda)\,\mathrm{e}^{-\lambda t} \\ &= -\lambda N(t) \end{align*}$$

   **~N~ est donc solution de $y'=-\lambda y$.** Il reste un millième des noyaux quand $\mathrm{e}^{-\lambda t}=\dfrac{1}{1000}$ :

   $$\begin{align*} -\lambda t &= -\ln(1000) \\ t &= \dfrac{8\ln(1000)}{\ln(2)} \\ t &\approx 79.7 \end{align*}$$

   **Il faut garder les déchets environ ~80~ jours, soit dix demi-vies.** Pour tout élément radioactif, chaque demi-vie divise par ~2~ le nombre moyen de noyaux. Après dix demi-vies, il est divisé par $2^{10}=1024$ : il reste un peu moins d'un millième des noyaux, quelle que soit la demi-vie.

4.
   a. La loi exponentielle est sans mémoire : un noyau intact le matin se désintègre dans la journée avec la même probabilité qu'un noyau neuf, $P(T\leqslant 1)$.

      $$p=1-\mathrm{e}^{-\lambda}=1-\left(\dfrac{1}{2}\right)^{1/8}\approx 0.0830$$

      Chaque jour est une épreuve de succès « le noyau se désintègre », de probabilité ~p~, quel que soit le passé. **Le rang ~K~ du premier succès suit la loi géométrique de paramètre ~p~.** L'évènement $\{K>8\}$ signifie que les ~8~ premiers jours sont des échecs :

      $$\begin{align*} P(K>8) &= (1-p)^8 \\ &= \left(\left(\dfrac{1}{2}\right)^{1/8}\right)^8 \\ &= \dfrac{1}{2} \end{align*}$$

      On retrouve la demi-vie de ~8~ jours.

   b. Chaque jour, on tire un nombre au hasard pour chaque noyau encore intact.

      ```python
      from random import random

      def demi_vie(n):
          p = 1 - 0.5 ** (1 / 8)
          intacts = n
          jours = 0
          while intacts > n / 2:
              perdus = 0
              for k in range(intacts):
                  if random() < p:
                      perdus = perdus + 1
              intacts = intacts - perdus
              jours = jours + 1
          return jours

      for essai in range(5):
          print(demi_vie(10000))
      ```

      **Le programme affiche des ~8~ et des ~9~.** Après ~8~ jours, il reste environ la moitié des noyaux. C'est parfois un peu plus de ~5000~ : il faut alors un jour de plus.
