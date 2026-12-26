Comment une messagerie devine-t-elle qu'un message est indésirable ? Elle regarde certains mots, et chaque mot modifie un nombre : la **cote**. La règle utilisée est une forme de la formule de Bayes, du nom de Thomas Bayes, qui vivait au XVIIIe siècle.

**Un premier outil : la cote.** Soit ~A~ un évènement de probabilité ~p~, avec $p\neq1$. La **cote** de ~A~ est le nombre :

$$c=\dfrac{P(A)}{P(\overline{A})}=\dfrac{p}{1-p}$$

*Exemple.* Sur ~100~ jours, il a plu ~20~ jours et il n'a pas plu ~80~ jours. On choisit un de ces jours au hasard. La probabilité qu'il ait plu est ~0.2~. La cote de la pluie est $\dfrac{0.2}{0.8}=\dfrac{1}{4}$ : ~1~ jour de pluie pour ~4~ jours sans pluie. On peut aussi la calculer avec les effectifs : $\dfrac{20}{80}=\dfrac{1}{4}$.

*Dans l'autre sens.* Si on connaît la cote ~c~, on retrouve la probabilité :

$$p=\dfrac{c}{1+c}$$

Ici, $c=\dfrac{1}{4}$ et $1+c=\dfrac{5}{4}$, donc $p=\dfrac{1}{4}\div\dfrac{5}{4}=\dfrac{1}{5}=0.2$.

**Un second outil : la règle de mise à jour.** On apprend qu'un évènement ~B~ est réalisé. La nouvelle cote de ~A~ est $\dfrac{P_B(A)}{P_B(\overline{A})}$. **Pour l'obtenir, on multiplie l'ancienne cote par un facteur :**

$$\text{facteur}=\dfrac{P_A(B)}{P_{\overline{A}}(B)}$$

Cette règle suppose que $P_{\overline{A}}(B)$ n'est pas nul. Elle sera démontrée à la question 1).

*Exemple.* Le matin était nuageux pour ~90~ % des jours de pluie, et pour ~30~ % des jours sans pluie.

| | matin nuageux | autre matin | total |
| --- | --- | --- | --- |
| pluie | $18$ | $2$ | $20$ |
| sans pluie | $24$ | $56$ | $80$ |

On apprend que le matin était nuageux. Avec les effectifs, la nouvelle cote de la pluie est $\dfrac{18}{24}=\dfrac{3}{4}$. Avec la règle, le facteur est $\dfrac{0.9}{0.3}=3$, et $\dfrac{1}{4}\times3=\dfrac{3}{4}$ : c'est le même résultat. La probabilité qu'il ait plu est maintenant $\dfrac{3}{4}\div\dfrac{7}{4}=\dfrac{3}{7}\approx0.429$.

*Une deuxième information.* Le vent soufflait pour ~50~ % des jours de pluie, et pour ~25~ % des jours sans pluie : le facteur est ~2~. On suppose que, **parmi les jours de pluie**, cette fréquence est la même que le matin soit nuageux ou non, et qu'il en est de même **parmi les jours sans pluie**. On peut alors multiplier de nouveau : $\dfrac{3}{4}\times2=\dfrac{3}{2}$. Les effectifs le confirment : $18\times0.5=9$ jours de pluie et $24\times0.25=6$ jours sans pluie, et $\dfrac{9}{6}=\dfrac{3}{2}$.

**Les messages.** Les données sont imaginaires. Une boîte contient ~1000~ messages : ~400~ indésirables et ~600~ utiles. On en choisit un au hasard. On note ~S~ « le message est indésirable » et ~G~ « le message contient le mot *gratuit* ». Voici la fréquence de quatre mots.

| mot | parmi les indésirables | parmi les utiles |
| --- | --- | --- |
| gratuit | $0.5$ | $0.05$ |
| urgent | $0.3$ | $0.06$ |
| cliquez | $0.2$ | $0.05$ |
| réunion | $0.02$ | $0.2$ |

**L'hypothèse du filtre.** Parmi les indésirables, la présence d'un mot ne change pas la fréquence des autres mots. De même parmi les utiles. On peut donc multiplier la cote par un facteur pour chaque mot présent. Cette hypothèse est dite **naïve**, car elle n'est pas toujours vraie. Le filtre ne tient pas compte des mots absents : un message qui ne contient aucun des mots du tableau garde la cote de départ.

1. Démontrer les deux outils.
   a. Démontrer la règle de mise à jour pour ~S~ et ~G~. On pourra écrire $P(S\cap G)$ de deux façons, comme un produit, et faire de même pour $P(\overline{S}\cap G)$.
   b. Démontrer que si $c=\dfrac{p}{1-p}$, alors $p=\dfrac{c}{1+c}$.
2. Mettre à jour la cote.
   a. Un message contient « gratuit ». Calculer la probabilité qu'il soit indésirable, avec la règle, puis avec les effectifs.
   b. Un message contient « gratuit » et « urgent ». Mêmes questions, avec les effectifs attendus en moyenne.
   c. Ce message contient en plus « réunion ». Que devient la probabilité ? Dépend-elle de l'ordre dans lequel on lit les mots ?
3. La corbeille. Le filtre envoie un message à la corbeille si la probabilité ~p~ qu'il soit indésirable vérifie $p\geqslant0.99$.
   a. Pour quelles cotes le message va-t-il à la corbeille ? Est-ce le cas s'il contient « gratuit » et « urgent » ? S'il contient « gratuit », « urgent » et « cliquez » ?
   b. En Python, écrire une fonction `cote_apres(cote, s, u)` qui renvoie la cote après la lecture d'un mot, de fréquence `s` parmi les indésirables et `u` parmi les utiles. Écrire aussi une fonction `proba(cote)` qui renvoie la probabilité. Les utiliser pour vérifier les résultats de la question a).
4. Les limites du filtre.
   a. Le mot « cadeau » a les mêmes fréquences que « gratuit », et les deux mots sont toujours ensemble. Un message contient ces deux mots. Comparer la probabilité que calcule le filtre et la vraie probabilité. Expliquer l'erreur.
   b. Le mot « facture » est dans ~30~ des ~600~ messages utiles, et dans aucun des ~400~ indésirables. Que calcule le filtre pour un message qui contient « facture », quels que soient ses autres mots ? Pourquoi est-ce gênant ?
   c. Pour éviter cela, on fait comme si la boîte contenait en plus quatre messages : un indésirable et un utile avec le mot, un indésirable et un utile sans le mot. Que devient la probabilité pour un message qui contient « gratuit », « urgent », « cliquez » et « facture » ?
