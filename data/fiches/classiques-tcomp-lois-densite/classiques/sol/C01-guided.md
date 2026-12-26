Pour un noyau, on ne connaît que des probabilités ; pour un très grand nombre de noyaux, ces probabilités deviennent presque des certitudes.

1.
   a. Pour la loi exponentielle de paramètre $\lambda$, $P(T\leqslant h)=1-\mathrm{e}^{-\lambda h}$. On résout :

      $$\begin{align*} 1-\mathrm{e}^{-\lambda h} &= \dfrac{1}{2} \\ \mathrm{e}^{-\lambda h} &= \dfrac{1}{2} \\ -\lambda h &= \ln\left(\dfrac{1}{2}\right) \\ \lambda h &= \ln(2) \end{align*}$$

      Comme $\lambda>0$, **$h=\dfrac{\ln(2)}{\lambda}$**. Avec ~h=8~, on obtient **$\lambda=\dfrac{\ln(2)}{8}\approx 0.0866$** par jour.

   b. Pour tout $t\geqslant 0$ :

      $$\begin{align*} P(T>t) &= \mathrm{e}^{-\lambda t} \\ &= \mathrm{e}^{-\ln(2)\times t/8} \\ &= \left(\mathrm{e}^{-\ln(2)}\right)^{t/8} \end{align*}$$

      Or $\mathrm{e}^{-\ln(2)}=\dfrac{1}{2}$. **Donc $P(T>t)=\left(\dfrac{1}{2}\right)^{t/8}$.** Tous les ~8~ jours, cette probabilité est divisée par ~2~.

2.
   a. L'espérance d'une loi exponentielle est l'inverse de son paramètre :

      $$E(T)=\dfrac{1}{\lambda}=\dfrac{8}{\ln(2)}\approx 11.5$$

      **Un noyau vit en moyenne environ ~11.5~ jours : c'est plus que la demi-vie.**

   b. On calcule la probabilité que ~T~ dépasse $\dfrac{1}{\lambda}$ :

      $$P\left(T>\dfrac{1}{\lambda}\right)=\mathrm{e}^{-\lambda\times\frac{1}{\lambda}}=\mathrm{e}^{-1}\approx 0.3679$$

      **Seulement ~37~ % des noyaux environ vivent plus longtemps que la moyenne.** La moitié des noyaux disparaît en ~8~ jours, mais quelques-uns durent très longtemps. Ces durées très longues tirent la moyenne vers le haut.

3.
   a. Comme $\dfrac{24}{8}=3$ :

      $$P(T>24)=\left(\dfrac{1}{2}\right)^3=\dfrac{1}{8}=0.125$$

   b. On sait que ~T>24~, et on cherche la probabilité que ~T~ dépasse ~24+8=32~. Une loi exponentielle est sans mémoire :

      $$P_{T>24}(T>32)=P(T>8)=\dfrac{1}{2}$$

      **Le noyau a une chance sur deux d'être encore intact ~8~ jours plus tard, comme un noyau tout neuf.** Un noyau ne vieillit pas.

   c. **La phrase est fausse.** La probabilité d'être intact après deux demi-vies est :

      $$P(T>16)=\left(\dfrac{1}{2}\right)^2=\dfrac{1}{4}$$

      Il reste en moyenne un quart des noyaux. La deuxième demi-vie ne fait disparaître que la moitié de ce qui restait.

4.
   a. Pour chaque noyau, « être intact après ~8~ jours » est un succès, de probabilité $P(T>8)=\dfrac{1}{2}$. On répète cette épreuve ~1000000~ de fois, de façon identique et indépendante, et ~R~ compte les succès. **~R~ suit donc la loi binomiale de paramètres ~1000000~ et $\dfrac{1}{2}$.** Son espérance est la moitié de ~1000000~, donc **$E(R)=500000$**. Son écart type est :

      $$\sqrt{1000000\times\dfrac{1}{2}\times\dfrac{1}{2}}=\sqrt{250000}=500$$

      Comme $\dfrac{500}{500000}=0.001$, **l'écart type ne représente que ~0.1~ % de l'espérance.**

   b. Pour un seul noyau, on ne peut rien prévoir : après ~8~ jours, il est intact ou désintégré, avec une chance sur deux. Pour l'échantillon, on sait presque tout. S'écarter de ~1~ % de l'espérance, c'est s'en écarter de ~5000~ noyaux, soit ~10~ écarts types : cela n'arrive pratiquement jamais. **Le hasard de chaque noyau donne une quasi-certitude pour l'ensemble.**

   c. À l'instant ~t~, chaque noyau est intact avec la probabilité $\mathrm{e}^{-\lambda t}$. Le nombre de noyaux intacts suit donc une loi binomiale, d'espérance :

      $$N(t)=1000000\,\mathrm{e}^{-\lambda t}$$

      On dérive :

      $$\begin{align*} N'(t) &= 1000000\times(-\lambda)\,\mathrm{e}^{-\lambda t} \\ &= -\lambda N(t) \end{align*}$$

      **~N~ est donc solution de l'équation différentielle $y'=-\lambda y$.** C'est la loi de décroissance radioactive des physiciens : à chaque instant, le nombre moyen de noyaux diminue à une vitesse proportionnelle à ce qui reste.

5.
   a. On cherche ~t~ tel que $\mathrm{e}^{-\lambda t}=\dfrac{1}{1000}$ :

      $$\begin{align*} -\lambda t &= -\ln(1000) \\ t &= \dfrac{\ln(1000)}{\lambda} \\ t &= \dfrac{8\ln(1000)}{\ln(2)} \\ t &\approx 79.7 \end{align*}$$

      **Il faut garder les déchets environ ~79.7~ jours**, donc ~80~ jours en pratique.

   b. Les ~80~ jours représentent dix demi-vies. Pour un élément de demi-vie ~h~, chaque demi-vie divise par ~2~ le nombre moyen de noyaux. Après dix demi-vies, il est divisé par $2^{10}=1024$ :

      $$P(T>10h)=\left(\dfrac{1}{2}\right)^{10}=\dfrac{1}{1024}$$

      **Il reste donc un peu moins d'un millième des noyaux, quelle que soit la demi-vie ~h~.** Seule la durée de l'attente change d'un élément à l'autre.

6.
   a. Un noyau intact le matin a déjà vécu un certain temps. La loi exponentielle est sans mémoire, donc la probabilité qu'il vive encore plus d'un jour est $P(T>1)$, comme pour un noyau neuf. **Il se désintègre donc dans la journée avec la probabilité $P(T\leqslant 1)$.** D'où :

      $$p=1-\mathrm{e}^{-\lambda}=1-\left(\dfrac{1}{2}\right)^{1/8}\approx 0.0830$$

   b. Chaque jour est une épreuve de succès « le noyau se désintègre », de probabilité ~p~, quel que soit le passé. ~K~ est le rang du premier succès. **~K~ suit donc la loi géométrique de paramètre ~p~.** L'évènement $\{K>8\}$ signifie que les ~8~ premiers jours sont des échecs :

      $$\begin{align*} P(K>8) &= (1-p)^8 \\ &= \left(\left(\dfrac{1}{2}\right)^{1/8}\right)^8 \\ &= \dfrac{1}{2} \end{align*}$$

      **On retrouve la demi-vie de ~8~ jours.**

   c. Chaque jour, on tire un nombre au hasard pour chaque noyau encore intact.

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
