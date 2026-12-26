Avant une élection, un institut interroge $1\,000$ personnes choisies au hasard : ~52~ % sont favorables au candidat A. Il n'y a que deux candidats, et chaque personne interrogée se prononce. A est-il vraiment devant ? Les données de cet exercice sont fictives.

**Le modèle.** On note $p$ la proportion de personnes favorables à A dans toute la population. Ce nombre est fixe, mais **inconnu**. On interroge $n$ personnes choisies au hasard. La population est très grande : on assimile ces choix à $n$ épreuves identiques et indépendantes, où le succès, « la personne est favorable à A », a la probabilité $p$. Le nombre $X$ de personnes favorables parmi les $n$ personnes interrogées suit donc la loi $\mathcal{B}(n\,;p)$. On note $F=\dfrac{X}{n}$ la fréquence des personnes favorables. Elle dépend des personnes choisies : c'est une variable aléatoire.

**Le problème inverse.** Jusqu'ici, on connaissait $p$ et on prévoyait $F$. Un sondage fait l'inverse : on observe une valeur de $F$, et on cherche $p$.

**Résultat admis.** Pour $n\geqslant1\,000$, et quel que soit $p$ :

$$P\left(p-\dfrac{1}{\sqrt{n}}\leqslant F\leqslant p+\dfrac{1}{\sqrt{n}}\right)\geqslant0.95$$

Autrement dit, la fréquence $F$ s'écarte de $p$ d'au plus $\dfrac{1}{\sqrt{n}}$, avec une probabilité d'au moins ~0.95~.

**Définition.** Une fois le sondage fait, on note $f$ la fréquence observée. L'**intervalle de confiance au niveau ~95~ %** est :

$$\left[f-\dfrac{1}{\sqrt{n}}\,;f+\dfrac{1}{\sqrt{n}}\right]$$

Le nombre $\dfrac{1}{\sqrt{n}}$ s'appelle la **marge d'erreur**. On estime que $p$ est dans cet intervalle, en sachant que la méthode se trompe parfois. Le niveau ~95~ % mesure la fiabilité de la méthode : la question 1) le précise.

**Exemple.** On interroge $1\,600$ personnes et on observe $f=0.3$. La marge d'erreur est $\dfrac{1}{\sqrt{1\,600}}=\dfrac{1}{40}=0.025$. L'intervalle de confiance est $[0.3-0.025\,;0.3+0.025]$, c'est-à-dire $[0.275\,;0.325]$.

1. **Retourner l'inégalité.** Montrer que, pour $n\geqslant1\,000$, l'intervalle $\left[F-\dfrac{1}{\sqrt{n}}\,;F+\dfrac{1}{\sqrt{n}}\right]$ contient $p$ avec une probabilité d'au moins ~0.95~. Dans cette phrase, qu'est-ce qui est aléatoire : $p$ ou l'intervalle ?
2. **Le sondage.** On a interrogé $1\,000$ personnes et observé $f=0.52$. Le candidat A est devant si $p>0.5$.
   a. Peut-on affirmer que A est devant ? On donnera les bornes de l'intervalle de confiance à ~0.001~ près.
   b. Un journaliste écrit : « $p$ a ~95~ % de chances d'être dans l'intervalle que l'on vient de calculer. » Expliquer pourquoi cette phrase est fausse, puis la corriger.
   c. On suppose que la fréquence observée reste ~0.52~. Combien de personnes faut-il interroger, au minimum, pour que l'intervalle soit entièrement au-dessus de ~0.5~ ?
3. **Vingt sondages.** Des instituts publient ~20~ sondages indépendants. On suppose que chaque intervalle de confiance manque la vraie proportion avec la probabilité ~0.05~. Combien d'intervalles la manquent en moyenne ? Quelle est la probabilité qu'au moins un la manque ? Interpréter.
4. **Une marge plus juste.** On admet que, lorsque $n$ est assez grand, on peut remplacer la marge $\dfrac{1}{\sqrt{n}}$ par $1.96\sqrt{\dfrac{f(1-f)}{n}}$ : le niveau de confiance est alors d'environ ~95~ %. Dans une autre élection, on interroge $1\,000$ personnes, et un candidat C obtient $f=0.03$. Comparer les intervalles donnés par les deux marges. Expliquer pourquoi les deux marges sont pourtant proches pour $f=0.52$.
5. **Ce que la marge ne dit pas.** Un site internet pose la même question à ses visiteurs : $1\,000\,000$ de volontaires répondent. Ce résultat est-il plus fiable que celui de l'institut ?
