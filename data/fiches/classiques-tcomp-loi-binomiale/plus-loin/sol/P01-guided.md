On ne connaît pas $p$, mais $F$ en est presque toujours proche : on part donc de la fréquence observée, et on cherche $p$ autour d'elle.

1.
   a. La marge d'erreur est $\dfrac{1}{\sqrt{1\,000}}\approx0.0316$. La condition s'écrit donc, avec des bornes arrondies, $0.4684\leqslant F\leqslant0.5316$. Comme $X=1\,000F$, elle équivaut à $468.4\leqslant X\leqslant531.6$. Or $X$ est un entier : **la condition équivaut à $469\leqslant X\leqslant531$**.

   b. Ici, $X$ suit la loi $\mathcal{B}(1\,000\,;0.5)$. La calculatrice donne :

      $$\begin{align*} P(469\leqslant X\leqslant531) &= P(X\leqslant531)-P(X\leqslant468) \\ &\approx 0.954 \end{align*}$$

      Cette probabilité dépasse ~0.95~ : **le résultat admis est vérifié dans ce cas**. Cela ne le démontre pas pour les autres valeurs de $n$ et de $p$.

   c. On compare $p(1-p)$ à $\dfrac{1}{4}$ :

      $$\dfrac{1}{4}-p(1-p)=p^2-p+\dfrac{1}{4}=\left(p-\dfrac{1}{2}\right)^2$$

      Un carré est positif ou nul, donc **$p(1-p)\leqslant\dfrac{1}{4}$**. Or $\sigma(X)=\sqrt{np(1-p)}$, et la fonction racine carrée est croissante. Donc :

      $$2\sigma(X)\leqslant2\sqrt{\dfrac{n}{4}}=\sqrt{n}$$

   d. $F$ s'écarte de $p$ d'au plus $\dfrac{1}{\sqrt{n}}$ si et seulement si $X$ s'écarte de $np$ d'au plus $n\times\dfrac{1}{\sqrt{n}}=\sqrt{n}$. D'après la question 1) c), $\sqrt{n}\geqslant2\sigma(X)$. **La marge laisse donc à $X$ un écart d'au moins deux écarts types.** Une variable binomiale s'écarte rarement plus de son espérance.

2.
   a. On traite chaque inégalité séparément, en ajoutant ou en retranchant $\dfrac{1}{\sqrt{n}}$ aux deux membres :

      $$\begin{align*} F-\dfrac{1}{\sqrt{n}}\leqslant p &\iff F\leqslant p+\dfrac{1}{\sqrt{n}} \\ p\leqslant F+\dfrac{1}{\sqrt{n}} &\iff p-\dfrac{1}{\sqrt{n}}\leqslant F \end{align*}$$

      **Les deux encadrements sont donc équivalents.** Si $F$ est proche de $p$, alors $p$ est proche de $F$.

   b. Dire que l'intervalle contient $p$, c'est dire que $F-\dfrac{1}{\sqrt{n}}\leqslant p\leqslant F+\dfrac{1}{\sqrt{n}}$. D'après la question 2) a), c'est le même évènement que celui du résultat admis. **Sa probabilité est donc d'au moins ~0.95~.**

   c. C'est **l'intervalle qui est aléatoire** : ses bornes dépendent de $F$, donc des personnes choisies. Un autre sondage donnerait un autre intervalle. Le nombre $p$ est inconnu, mais fixe.

3.
   a. La marge d'erreur est $\dfrac{1}{\sqrt{1\,000}}\approx0.0316$. Les bornes sont $0.52-0.0316=0.4884$ et $0.52+0.0316=0.5516$. L'intervalle de confiance est environ **$[0.488\,;0.552]$**.

      Il contient des nombres inférieurs à ~0.5~, comme ~0.49~ : ce sondage est compatible avec une défaite de A. **On ne peut pas affirmer que A est devant.** On ne peut pas non plus affirmer le contraire.

   b. Une fois l'intervalle calculé, il n'y a plus de hasard : $p$ est un nombre fixe et les bornes sont des nombres fixes. Soit $p$ est dans cet intervalle, soit il n'y est pas. On ne sait simplement pas lequel des deux cas est vrai. Le hasard était dans le choix des personnes, avant le calcul.

      **Phrase correcte : « La méthode qui a donné cet intervalle réussit, en moyenne, au moins ~95~ fois sur ~100~. »**

   c. La borne inférieure doit dépasser ~0.5~. Les nombres comparés sont strictement positifs, donc :

      $$\begin{align*} 0.52-\dfrac{1}{\sqrt{n}}>0.5 &\iff \dfrac{1}{\sqrt{n}}<0.02 \\ &\iff \sqrt{n}>50 \\ &\iff n>2\,500 \end{align*}$$

      **Il faut interroger au moins $2\,501$ personnes.** Une avance de deux points sur ~0.5~ ne se voit qu'avec un grand sondage.

   d. On a $\dfrac{1}{2}\times\dfrac{1}{\sqrt{n}}=\dfrac{1}{\sqrt{4n}}$. **Il faut multiplier $n$ par ~4~.**

      Pour une marge de ~0.01~, il faut $\sqrt{n}=100$, donc $n=100^2$. **Il faut interroger $10\,000$ personnes.** C'est ~10~ fois plus que l'institut, pour une marge environ ~3~ fois plus petite.

4.
   a. L'intervalle de confiance contient $p$ si $p$ est entre `f - marge` et `f + marge`. La variable `compte` donne le nombre d'intervalles qui contiennent $p$.

      ```python
      from math import sqrt
      from random import random

      def sondage(n, p):
          x = 0
          for i in range(n):
              if random() < p:
                  x = x + 1
          return x / n

      n = 1000
      p = 0.52
      marge = 1 / sqrt(n)
      compte = 0
      for j in range(1000):
          f = sondage(n, p)
          if f - marge <= p <= f + marge:
              compte = compte + 1
      print(compte / 1000)
      ```

   b. Ici, $X$ suit la loi $\mathcal{B}(1\,000\,;0.52)$. La calculatrice donne :

      $$\begin{align*} P(489\leqslant X\leqslant551) &= P(X\leqslant551)-P(X\leqslant488) \\ &\approx 0.954 \end{align*}$$

      **On peut attendre un nombre proche de ~0.954~**, qui change un peu à chaque exécution. Environ ~95~ % des sondages simulés donnent un intervalle qui contient $p$ ; les autres se trompent, sans que personne ait fait d'erreur.

      Le dessin montre les intervalles de ~20~ sondages simulés, avec $n=1\,000$ et $p=0.52$. Ici, un seul intervalle, en orange, manque $p$.

      ```figure
      fenetre: 43.5 ; 58.5 ; -0.3 ; 9.3
      taille: moyenne
      description: Vingt segments horizontaux, un par sondage simulé, et un trait vertical pour p = 0.52. Dix-neuf segments coupent le trait vertical. Le treizième, en orange, s'arrête à gauche du trait.
      ---
      segment(point(52, 0, visible=faux), point(52, 8.4, visible=faux), couleur="noir")
      texte(52, 8.85, "p = 0.52")
      segment(point(50.84, 8.0, visible=faux), point(57.16, 8.0, visible=faux), couleur="bleu")
      segment(point(47.04, 7.6, visible=faux), point(53.36, 7.6, visible=faux), couleur="bleu")
      segment(point(50.34, 7.2, visible=faux), point(56.66, 7.2, visible=faux), couleur="bleu")
      segment(point(48.34, 6.8, visible=faux), point(54.66, 6.8, visible=faux), couleur="bleu")
      segment(point(49.84, 6.4, visible=faux), point(56.16, 6.4, visible=faux), couleur="bleu")
      segment(point(50.24, 6.0, visible=faux), point(56.56, 6.0, visible=faux), couleur="bleu")
      segment(point(47.94, 5.6, visible=faux), point(54.26, 5.6, visible=faux), couleur="bleu")
      segment(point(51.24, 5.2, visible=faux), point(57.56, 5.2, visible=faux), couleur="bleu")
      segment(point(49.84, 4.8, visible=faux), point(56.16, 4.8, visible=faux), couleur="bleu")
      segment(point(50.64, 4.4, visible=faux), point(56.96, 4.4, visible=faux), couleur="bleu")
      segment(point(49.34, 4.0, visible=faux), point(55.66, 4.0, visible=faux), couleur="bleu")
      segment(point(51.54, 3.6, visible=faux), point(57.86, 3.6, visible=faux), couleur="bleu")
      segment(point(44.04, 3.2, visible=faux), point(50.36, 3.2, visible=faux), couleur="orange", epaisseur=3)
      segment(point(49.94, 2.8, visible=faux), point(56.26, 2.8, visible=faux), couleur="bleu")
      segment(point(48.04, 2.4, visible=faux), point(54.36, 2.4, visible=faux), couleur="bleu")
      segment(point(51.14, 2.0, visible=faux), point(57.46, 2.0, visible=faux), couleur="bleu")
      segment(point(48.14, 1.6, visible=faux), point(54.46, 1.6, visible=faux), couleur="bleu")
      segment(point(51.54, 1.2, visible=faux), point(57.86, 1.2, visible=faux), couleur="bleu")
      segment(point(48.54, 0.8, visible=faux), point(54.86, 0.8, visible=faux), couleur="bleu")
      segment(point(49.44, 0.4, visible=faux), point(55.76, 0.4, visible=faux), couleur="bleu")
      ```

   c. Chaque intervalle a deux issues : il manque la vraie proportion (succès, de probabilité ~0.05~) ou il la contient. On répète cette épreuve ~20~ fois, de façon identique et indépendante, et $R$ compte les succès. Donc $R$ suit la loi $\mathcal{B}(20\,;0.05)$, et :

      $$E(R)=20\times0.05=1$$

      $$\begin{align*} P(R\geqslant1) &= 1-P(R=0) \\ &= 1-0.95^{20} \\ &\approx 0.64 \end{align*}$$

      **En moyenne, un intervalle sur les ~20~ manque la vraie proportion. La probabilité qu'au moins un la manque est d'environ ~0.64~.** Quand on publie ~20~ sondages, il est donc normal que l'un d'eux se trompe, même si tous sont bien faits.

5.
   a. La nouvelle marge est :

      $$1.96\sqrt{\dfrac{0.52\times0.48}{1\,000}}\approx0.0310$$

      **Cette marge est presque égale à $\dfrac{1}{\sqrt{1\,000}}\approx0.0316$**, et un peu plus petite.

   b. Avec la marge $\dfrac{1}{\sqrt{1\,000}}\approx0.0316$, on obtient environ $[-0.002\,;0.062]$. **Cet intervalle est absurde** : une proportion n'est jamais négative.

      La nouvelle marge est :

      $$1.96\sqrt{\dfrac{0.03\times0.97}{1\,000}}\approx0.0106$$

      Elle donne environ **$[0.019\,;0.041]$**. Cet intervalle est trois fois plus étroit et ne contient aucun nombre négatif.

   c. La nouvelle marge dépend du produit $f(1-f)$. La fonction $x\mapsto x(1-x)$ a pour maximum $\dfrac{1}{4}$, atteint en $\dfrac{1}{2}$, et elle s'annule en ~0~ et en ~1~.

      Pour $f=0.52$, le produit vaut ~0.2496~ : il est presque maximal. La nouvelle marge est alors proche de $1.96\sqrt{\dfrac{1}{4n}}=\dfrac{0.98}{\sqrt{n}}$, donc de $\dfrac{1}{\sqrt{n}}$.

      Pour $f=0.03$, le produit vaut seulement ~0.0291~ : la nouvelle marge est bien plus petite. **La marge $\dfrac{1}{\sqrt{n}}$ convient à toutes les valeurs de $p$, mais elle est trop large quand $p$ est proche de ~0~ ou de ~1~.**

6. On trouve $\dfrac{1}{\sqrt{1\,000\,000}}=\dfrac{1}{1\,000}=0.001$. Cette marge est minuscule, mais elle n'a ici aucun sens : **le calcul suppose des personnes choisies au hasard**. Or les visiteurs du site ne représentent pas toute la population, et ceux qui répondent l'ont décidé eux-mêmes.

   **Non, ce résultat n'est pas plus fiable** : il peut être très loin de la vérité. La marge d'erreur ne mesure que le hasard du tirage. Elle ne tient compte ni d'une population mal choisie, ni des réponses de volontaires, ni des réponses non sincères. Interroger plus de monde ne corrige pas ces défauts.
