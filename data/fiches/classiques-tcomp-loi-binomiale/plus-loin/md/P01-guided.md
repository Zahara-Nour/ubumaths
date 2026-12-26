Avant une élection, un institut interroge $1\,000$ personnes choisies au hasard : ~52~ % sont favorables au candidat A. Il n'y a que deux candidats, et chaque personne interrogée se prononce. A est-il vraiment devant ? Les données de cet exercice sont fictives.

**Le modèle.** On note $p$ la proportion de personnes favorables à A dans toute la population. Ce nombre est fixe, mais **inconnu**. On interroge $n$ personnes choisies au hasard. La population est très grande : on assimile ces choix à $n$ épreuves identiques et indépendantes, où le succès, « la personne est favorable à A », a la probabilité $p$. Le nombre $X$ de personnes favorables parmi les $n$ personnes interrogées suit donc la loi $\mathcal{B}(n\,;p)$. On note $F=\dfrac{X}{n}$ la fréquence des personnes favorables. Elle dépend des personnes choisies : c'est une variable aléatoire.

**Le problème inverse.** Jusqu'ici, on connaissait $p$ et on prévoyait $F$. Un sondage fait l'inverse : on observe une valeur de $F$, et on cherche $p$.

**Résultat admis.** Pour $n\geqslant1\,000$, et quel que soit $p$ :

$$P\left(p-\dfrac{1}{\sqrt{n}}\leqslant F\leqslant p+\dfrac{1}{\sqrt{n}}\right)\geqslant0.95$$

Autrement dit, la fréquence $F$ s'écarte de $p$ d'au plus $\dfrac{1}{\sqrt{n}}$, avec une probabilité d'au moins ~0.95~.

**Définition.** Une fois le sondage fait, on note $f$ la fréquence observée. L'**intervalle de confiance au niveau ~95~ %** est :

$$\left[f-\dfrac{1}{\sqrt{n}}\,;f+\dfrac{1}{\sqrt{n}}\right]$$

Le nombre $\dfrac{1}{\sqrt{n}}$ s'appelle la **marge d'erreur**. On estime que $p$ est dans cet intervalle, en sachant que la méthode se trompe parfois. Le niveau ~95~ % mesure la fiabilité de la méthode : la question 2) le précise.

**Exemple.** On interroge $1\,600$ personnes et on observe $f=0.3$. La marge d'erreur est $\dfrac{1}{\sqrt{1\,600}}=\dfrac{1}{40}=0.025$. L'intervalle de confiance est $[0.3-0.025\,;0.3+0.025]$, c'est-à-dire $[0.275\,;0.325]$.

1. **Un cas où l'on connaît $p$.** On prend $n=1\,000$ et $p=0.5$.
   a. Calculer la marge d'erreur, à ~0.0001~ près. Montrer que $F$ s'écarte de $p$ d'au plus cette marge si et seulement si $469\leqslant X\leqslant531$.
   b. À la calculatrice, déterminer $P(469\leqslant X\leqslant531)$. Le résultat admis est-il vérifié dans ce cas ?
   c. D'où vient $\dfrac{1}{\sqrt{n}}$ ? On revient à $n$ et $p$ quelconques. Montrer que $p(1-p)\leqslant\dfrac{1}{4}$, puis que $2\sigma(X)\leqslant\sqrt{n}$.
   d. L'écart entre $F$ et $p$ est l'écart entre $X$ et son espérance $np$, divisé par $n$. En déduire que la marge $\dfrac{1}{\sqrt{n}}$ laisse $X$ s'écarter de son espérance d'au moins deux écarts types.
2. **Retourner l'inégalité.**
   a. Montrer que $p-\dfrac{1}{\sqrt{n}}\leqslant F\leqslant p+\dfrac{1}{\sqrt{n}}$ équivaut à $F-\dfrac{1}{\sqrt{n}}\leqslant p\leqslant F+\dfrac{1}{\sqrt{n}}$.
   b. En déduire que, pour $n\geqslant1\,000$, l'intervalle $\left[F-\dfrac{1}{\sqrt{n}}\,;F+\dfrac{1}{\sqrt{n}}\right]$ contient $p$ avec une probabilité d'au moins ~0.95~.
   c. Dans cette phrase, qu'est-ce qui est aléatoire : $p$ ou l'intervalle ?
3. **Le sondage.** On a interrogé $1\,000$ personnes et observé $f=0.52$. Le candidat A est devant si $p>0.5$.
   a. Calculer l'intervalle de confiance au niveau ~95~ %, avec des bornes à ~0.001~ près. Peut-on affirmer que A est devant ?
   b. Un journaliste écrit : « $p$ a ~95~ % de chances d'être dans l'intervalle que l'on vient de calculer. » Expliquer pourquoi cette phrase est fausse, puis la corriger.
   c. On suppose que la fréquence observée reste ~0.52~. Combien de personnes faut-il interroger, au minimum, pour que l'intervalle soit entièrement au-dessus de ~0.5~ ?
   d. Par combien faut-il multiplier $n$ pour diviser la marge d'erreur par ~2~ ? Combien de personnes faut-il interroger pour une marge de ~0.01~, soit un point de pourcentage ?
4. **Voir les ~95~ %.** On simule des sondages. On choisit $p=0.52$ : cette fois, on connaît la vraie proportion. L'instruction `random()` donne un nombre au hasard entre ~0~ et ~1~ ; il est inférieur à $p$ avec la probabilité $p$.
   a. La fonction `sondage(n, p)` renvoie la fréquence observée dans un sondage simulé. Compléter le programme pour qu'il affiche la proportion des $1\,000$ intervalles de confiance qui contiennent $p$.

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
          if .........:
              compte = compte + 1
      print(compte / 1000)
      ```

   b. Avec $n=1\,000$ et $p=0.52$, l'intervalle contient $p$ si et seulement si $489\leqslant X\leqslant551$. À la calculatrice, déterminer la probabilité de cet évènement. Quel affichage peut-on attendre du programme ?
   c. Des instituts publient ~20~ sondages indépendants. On suppose que chaque intervalle manque la vraie proportion avec la probabilité ~0.05~. On note $R$ le nombre d'intervalles qui la manquent. Calculer $E(R)$, puis $P(R\geqslant1)$. Interpréter.
5. **Une marge plus juste.** On admet que, lorsque $n$ est assez grand, on peut remplacer la marge $\dfrac{1}{\sqrt{n}}$ par $1.96\sqrt{\dfrac{f(1-f)}{n}}$ : le niveau de confiance est alors d'environ ~95~ %. On garde $n=1\,000$.
   a. Calculer cette nouvelle marge pour $f=0.52$. La comparer à $\dfrac{1}{\sqrt{n}}$.
   b. Dans une autre élection, un candidat C obtient $f=0.03$. Calculer les intervalles donnés par les deux marges, avec des bornes à ~0.001~ près. Lequel est absurde ?
   c. Expliquer pourquoi les deux marges sont proches pour $f=0.52$, mais pas pour $f=0.03$.
6. **Ce que la marge ne dit pas.** Un site internet pose la même question à ses visiteurs : $1\,000\,000$ de volontaires répondent. Calculer $\dfrac{1}{\sqrt{n}}$. Ce résultat est-il plus fiable que celui de l'institut ?
