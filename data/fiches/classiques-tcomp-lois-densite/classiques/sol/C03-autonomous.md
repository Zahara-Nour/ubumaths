Quand les bus sont irréguliers, le voyageur tombe plus souvent dans un grand intervalle que dans un petit : c'est la clé de tout l'exercice.

1.
   a. L'espérance de la loi uniforme sur $[0\,;10]$ est le milieu de l'intervalle. **L'attente moyenne est de ~5~ minutes** : avec des bus réguliers, la phrase est vraie.
   b. Un intervalle court et un intervalle long forment un cycle de ~20~ minutes. Le voyageur arrive pendant l'intervalle court avec la probabilité $\dfrac{5}{20}=\dfrac{1}{4}$, et pendant l'intervalle long avec la probabilité $\dfrac{15}{20}=\dfrac{3}{4}$. Dans un intervalle, il arrive à un instant au hasard et attend en moyenne la moitié de cet intervalle, soit ~2.5~ ou ~7.5~ minutes :

      $$\begin{align*} \dfrac{1}{4}\times 2.5+\dfrac{3}{4}\times 7.5 &= 0.625+5.625 \\ &= 6.25 \end{align*}$$

      **L'attente moyenne est de ~6.25~ minutes** : la phrase est fausse. Il passe pourtant toujours un bus toutes les ~10~ minutes en moyenne.

2. Un bus passe aux instants ~0~, ~5~ et ~20~ du cycle. Attendre au plus ~t~ minutes, c'est arriver au plus ~t~ minutes avant un bus.

   - Si $0\leqslant t\leqslant 5$, ~T~ doit être entre ~5-t~ et ~5~, ou entre ~20-t~ et ~20~. La longueur totale est ~2t~, donc $F(t)=\dfrac{2t}{20}$, c'est-à-dire **$F(t)=\dfrac{t}{10}$**.
   - Si $5\leqslant t\leqslant 15$, ~T~ doit être entre ~0~ et ~5~, ou entre ~20-t~ et ~20~. La longueur totale est ~5+t~, donc **$F(t)=\dfrac{5+t}{20}$**.

   On dérive : **$f(t)=\dfrac{1}{10}$ sur $[0\,;5]$ et $f(t)=\dfrac{1}{20}$ sur $]5\,;15]$.** La valeur choisie en ~5~ ne change aucune probabilité. L'aire sous la courbe vaut bien ~1~ :

   $$5\times\dfrac{1}{10}+10\times\dfrac{1}{20}=\dfrac{1}{2}+\dfrac{1}{2}=1$$

   L'espérance est l'intégrale de $t\times f(t)$, que l'on coupe en ~5~ :

   $$\begin{align*} E(W) &= \displaystyle\int_0^5 \dfrac{t}{10}\,\mathrm{d}t+\displaystyle\int_5^{15} \dfrac{t}{20}\,\mathrm{d}t \\ &= \left[\dfrac{t^2}{20}\right]_0^5+\left[\dfrac{t^2}{40}\right]_5^{15} \\ &= \dfrac{25}{20}+\dfrac{225-25}{40} \\ &= 1.25+5=6.25 \end{align*}$$

   **On retrouve ~6.25~ minutes.** Enfin :

   $$P(W>10)=1-F(10)=1-\dfrac{15}{20}=\dfrac{1}{4}$$

   **Un voyageur sur quatre attend plus de ~10~ minutes**, ce qui n'arrive jamais avec des bus réguliers.

3.
   a. Le cycle dure encore ~20~ minutes. On refait le calcul de la question 1) b) avec les longueurs ~10-d~ et ~10+d~ :

      $$\begin{align*} &\dfrac{10-d}{20}\times\dfrac{10-d}{2}+\dfrac{10+d}{20}\times\dfrac{10+d}{2} \\ &= \dfrac{(10-d)^2+(10+d)^2}{40} \\ &= \dfrac{200+2d^2}{40} \\ &= 5+\dfrac{d^2}{20} \end{align*}$$

      **L'attente moyenne est $5+\dfrac{d^2}{20}$.** Elle augmente avec ~d~ sur $[0\,;10]$. **Elle est la plus petite pour ~d=0~ : ~5~ minutes, avec des bus réguliers. Elle est la plus grande pour ~d=10~ : ~10~ minutes.** Dans ce cas, les intervalles durent ~0~ et ~20~ minutes : les bus passent deux par deux.

   b. Le voyageur tombe dans un intervalle de ~5~ minutes avec la probabilité $\dfrac{1}{4}$, et de ~15~ minutes avec la probabilité $\dfrac{3}{4}$. La longueur moyenne est :

      $$\dfrac{1}{4}\times 5+\dfrac{3}{4}\times 15=1.25+11.25=12.5$$

      **L'intervalle où tombe le voyageur dure en moyenne ~12.5~ minutes, et non ~10~.** Un intervalle long occupe plus de temps, donc on y tombe plus souvent. L'attente moyenne est la moitié de ~12.5~ dans cet exemple, et non la moitié de ~10~ : c'est tout le paradoxe.

   c. L'effectif moyen d'une classe est $\dfrac{10+30}{2}=20$ élèves. Mais dix élèves répondent ~10~ et trente élèves répondent ~30~ :

      $$\dfrac{10\times 10+30\times 30}{40}=\dfrac{1000}{40}=25$$

      **La moyenne des réponses est ~25~, plus que l'effectif moyen.** La grande classe est citée plus souvent, comme l'intervalle long reçoit plus de voyageurs.

4. Une loi exponentielle est sans mémoire. Quel que soit le temps écoulé depuis le dernier bus, l'attente du voyageur, notée ~Z~, suit la même loi que la durée entre deux bus : la loi exponentielle de moyenne ~10~, donc de paramètre $\dfrac{1}{10}=0.1$. **L'attente moyenne est de ~10~ minutes : le double de celle des bus réguliers.** De plus :

   $$\begin{align*} P(Z>10) &= \mathrm{e}^{-0.1\times 10}=\mathrm{e}^{-1}\approx 0.3679 \\ P(Z>15) &= \mathrm{e}^{-0.1\times 15}=\mathrm{e}^{-1.5}\approx 0.2231 \end{align*}$$

   **Plus d'un voyageur sur trois attend plus de ~10~ minutes, et plus d'un sur cinq, plus d'un quart d'heure.**
