Quand les bus sont irréguliers, le voyageur tombe plus souvent dans un grand intervalle que dans un petit : c'est la clé de tout l'exercice.

1.
   a. L'espérance de la loi uniforme sur $[0\,;10]$ est le milieu de l'intervalle : $E(A)=\dfrac{0+10}{2}=5$. **L'attente moyenne est de ~5~ minutes** : avec des bus réguliers, la phrase est vraie.
   b. La probabilité est la longueur de $[7\,;10]$ divisée par celle de $[0\,;10]$ :

      $$P(A>7)=\dfrac{10-7}{10}=0.3$$

2.
   a. L'intervalle long occupe ~15~ minutes sur les ~20~ du cycle. ~T~ est uniforme, donc la probabilité est $\dfrac{15}{20}=\dfrac{3}{4}$. **Trois voyageurs sur quatre tombent dans un intervalle long**, alors qu'un intervalle sur deux seulement est long.
   b. Dans un intervalle donné, le voyageur arrive à un instant au hasard : il attend en moyenne la moitié de l'intervalle. C'est ~2.5~ minutes dans un intervalle court et ~7.5~ minutes dans un intervalle long. On pondère par les probabilités $\dfrac{1}{4}$ et $\dfrac{3}{4}$ :

      $$\begin{align*} \dfrac{1}{4}\times 2.5+\dfrac{3}{4}\times 7.5 &= 0.625+5.625 \\ &= 6.25 \end{align*}$$

      **L'attente moyenne est de ~6.25~ minutes, et non de ~5~ minutes.** Il passe pourtant toujours un bus toutes les ~10~ minutes en moyenne.

3.
   a. Un bus passe aux instants ~0~, ~5~ et ~20~ du cycle. Attendre au plus ~t~ minutes, c'est arriver au plus ~t~ minutes avant un bus.

      - Si $0\leqslant t\leqslant 5$, ~T~ doit être entre ~5-t~ et ~5~, ou entre ~20-t~ et ~20~. Cela fait deux intervalles de longueur ~t~, donc $F(t)=\dfrac{2t}{20}$, c'est-à-dire **$F(t)=\dfrac{t}{10}$**.
      - Si $5\leqslant t\leqslant 15$, tous les voyageurs arrivés entre ~0~ et ~5~ conviennent, ainsi que ceux arrivés entre ~20-t~ et ~20~. La longueur totale est ~5+t~, donc **$F(t)=\dfrac{5+t}{20}$**.

   b. Une densité est la dérivée de la fonction de répartition. **Donc $f(t)=\dfrac{1}{10}$ sur $[0\,;5]$ et $f(t)=\dfrac{1}{20}$ sur $]5\,;15]$.** La valeur choisie en ~5~ ne change aucune probabilité. L'aire sous la courbe est celle de deux rectangles :

      $$5\times\dfrac{1}{10}+10\times\dfrac{1}{20}=\dfrac{1}{2}+\dfrac{1}{2}=1$$

   c. On intègre $t\times f(t)$, en coupant en ~5~ avec la relation de Chasles :

      $$\begin{align*} E(W) &= \displaystyle\int_0^5 \dfrac{t}{10}\,\mathrm{d}t+\displaystyle\int_5^{15} \dfrac{t}{20}\,\mathrm{d}t \\ &= \left[\dfrac{t^2}{20}\right]_0^5+\left[\dfrac{t^2}{40}\right]_5^{15} \\ &= \dfrac{25}{20}+\dfrac{225-25}{40} \\ &= 1.25+5=6.25 \end{align*}$$

      **On retrouve ~6.25~ minutes.** De plus :

      $$P(W>10)=1-F(10)=1-\dfrac{15}{20}=\dfrac{1}{4}$$

      **Un voyageur sur quatre attend plus de ~10~ minutes**, ce qui n'arrive jamais avec des bus réguliers.

4.
   a. Le cycle dure encore ~20~ minutes. Le voyageur tombe dans l'intervalle court avec la probabilité $\dfrac{10-d}{20}$, et il attend alors $\dfrac{10-d}{2}$ en moyenne. De même pour l'intervalle long, avec ~10+d~. L'attente moyenne est :

      $$\begin{align*} &\dfrac{10-d}{20}\times\dfrac{10-d}{2}+\dfrac{10+d}{20}\times\dfrac{10+d}{2} \\ &= \dfrac{(10-d)^2+(10+d)^2}{40} \\ &= \dfrac{200+2d^2}{40} \\ &= 5+\dfrac{d^2}{20} \end{align*}$$

      **L'attente moyenne est bien $5+\dfrac{d^2}{20}$.** Pour ~d=5~, on retrouve ~6.25~.

   b. Comme $d^2\geqslant 0$, **l'attente moyenne est la plus petite pour ~d=0~, c'est-à-dire pour des bus réguliers** : elle vaut alors ~5~ minutes. Pour ~d=10~, les intervalles durent ~0~ et ~20~ minutes : les bus passent deux par deux, et l'attente moyenne est $5+\dfrac{100}{20}=10$ minutes. **Elle a doublé.**

   c. Le voyageur tombe dans un intervalle de ~5~ minutes avec la probabilité $\dfrac{1}{4}$, et de ~15~ minutes avec la probabilité $\dfrac{3}{4}$. La longueur moyenne est :

      $$\dfrac{1}{4}\times 5+\dfrac{3}{4}\times 15=1.25+11.25=12.5$$

      **L'intervalle où tombe le voyageur dure en moyenne ~12.5~ minutes, et non ~10~.** Un intervalle long occupe plus de temps, donc on y tombe plus souvent. L'attente moyenne est la moitié de ~12.5~ dans cet exemple, soit ~6.25~ minutes. C'est tout le paradoxe.

5.
   a. Supposons que le dernier bus est passé depuis ~s~ minutes. La durée entre deux bus suit une loi exponentielle, qui est sans mémoire : la probabilité d'attendre encore plus de ~t~ minutes ne dépend pas de ~s~. **L'attente ~Z~ suit donc toujours la même loi que la durée entre deux bus, la loi exponentielle de moyenne ~10~.** **L'attente moyenne est de ~10~ minutes : le double de celle des bus réguliers.**
   b. Le paramètre est l'inverse de la moyenne : $\dfrac{1}{10}=0.1$. Donc :

      $$\begin{align*} P(Z>10) &= \mathrm{e}^{-0.1\times 10}=\mathrm{e}^{-1}\approx 0.3679 \\ P(Z>15) &= \mathrm{e}^{-0.1\times 15}=\mathrm{e}^{-1.5}\approx 0.2231 \end{align*}$$

      **Plus d'un voyageur sur trois attend plus de ~10~ minutes, et plus d'un sur cinq, plus d'un quart d'heure.**

6.
   a. L'effectif moyen est $\dfrac{10+30}{2}=20$ élèves par classe.
   b. Dix élèves répondent ~10~ et trente élèves répondent ~30~ :

      $$\dfrac{10\times 10+30\times 30}{40}=\dfrac{1000}{40}=25$$

      **La moyenne des réponses est ~25~, plus que l'effectif moyen d'une classe.** La grande classe compte plus d'élèves, donc elle est citée plus souvent, comme l'intervalle long reçoit plus de voyageurs. **Interroger les classes ou interroger les élèves, ce n'est pas la même moyenne.**
