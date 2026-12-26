Comment une messagerie devine-t-elle qu'un message est indésirable ? Elle regarde certains mots, et chaque mot modifie un nombre : la **cote**. La règle utilisée est une forme de la formule de Bayes, du nom de Thomas Bayes, qui vivait au XVIIIe siècle.

**Un premier outil : la cote.** Soit ~A~ un évènement de probabilité ~p~, avec $p\neq1$. La **cote** de ~A~ est le nombre :

$$c=\dfrac{P(A)}{P(\overline{A})}=\dfrac{p}{1-p}$$

*Exemple.* Sur ~100~ jours, il a plu ~20~ jours et il n'a pas plu ~80~ jours. On choisit un de ces jours au hasard. La probabilité qu'il ait plu est ~0.2~. La cote de la pluie est $\dfrac{0.2}{0.8}=\dfrac{1}{4}$ : ~1~ jour de pluie pour ~4~ jours sans pluie. On peut aussi la calculer avec les effectifs : $\dfrac{20}{80}=\dfrac{1}{4}$.

*Dans l'autre sens.* Si on connaît la cote ~c~, on retrouve la probabilité :

$$p=\dfrac{c}{1+c}$$

Ici, $c=\dfrac{1}{4}$ et $1+c=\dfrac{5}{4}$, donc $p=\dfrac{1}{4}\div\dfrac{5}{4}=\dfrac{1}{5}=0.2$.

**Un second outil : la règle de mise à jour.** On apprend qu'un évènement ~B~ est réalisé. La nouvelle cote de ~A~ est $\dfrac{P_B(A)}{P_B(\overline{A})}$. **Pour l'obtenir, on multiplie l'ancienne cote par un facteur :**

$$\text{facteur}=\dfrac{P_A(B)}{P_{\overline{A}}(B)}$$

Cette règle suppose que $P_{\overline{A}}(B)$ n'est pas nul. Elle sera démontrée à la question 2).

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

1. Un premier mot, avec les effectifs.
   a. Recopier et compléter le tableau.

      | | $G$ | $\overline{G}$ | total |
      | --- | --- | --- | --- |
      | $S$ | $\ldots$ | $\ldots$ | $400$ |
      | $\overline{S}$ | $\ldots$ | $\ldots$ | $600$ |
      | total | $\ldots$ | $\ldots$ | $1000$ |

   b. Un message contient « gratuit ». Calculer la probabilité qu'il soit indésirable.
   c. Calculer la cote de ~S~ avant de lire le message, puis sa cote quand on sait que ~G~ est réalisé. Par combien a-t-elle été multipliée ? Vérifier que c'est le facteur donné par la règle.
2. Démontrer les deux outils.
   a. Écrire $P(S\cap G)$ comme un produit qui contient ~P(S)~. Faire de même pour $P(\overline{S}\cap G)$ avec $P(\overline{S})$.
   b. Expliquer pourquoi $\dfrac{P_G(S)}{P_G(\overline{S})}=\dfrac{P(S\cap G)}{P(\overline{S}\cap G)}$.
   c. En déduire la règle de mise à jour pour ~S~ et ~G~.
   d. On part de $c=\dfrac{p}{1-p}$. Montrer que ~c=p(1+c)~, puis retrouver $p=\dfrac{c}{1+c}$.
3. Plusieurs mots.
   a. Un message contient « gratuit » et « urgent ». Calculer le facteur du mot « urgent », la nouvelle cote, puis la probabilité que le message soit indésirable.
   b. Retrouver cette probabilité avec les effectifs attendus en moyenne : parmi les messages qui contiennent « gratuit », combien contiennent aussi « urgent » ?
   c. Le message contient en plus « réunion ». Que deviennent la cote et la probabilité ?
   d. L'ordre dans lequel on lit les mots change-t-il le résultat ?
4. La corbeille. Le filtre envoie un message à la corbeille si la probabilité ~p~ qu'il soit indésirable vérifie $p\geqslant0.99$.
   a. Montrer que cela revient à dire que la cote vérifie $c\geqslant99$.
   b. Un message contient « gratuit » et « urgent ». Va-t-il à la corbeille ?
   c. Un autre message contient « gratuit », « urgent » et « cliquez ». Va-t-il à la corbeille ?
5. Le programme. Dans la fonction `cote_apres`, le nombre `s` est la fréquence du mot parmi les indésirables et `u` sa fréquence parmi les utiles.
   a. Compléter les deux fonctions.

      ```python
      def cote_apres(cote, s, u):
          return .........

      def proba(cote):
          return .........

      c = 400 / 600
      c = cote_apres(c, 0.5, 0.05)
      c = cote_apres(c, 0.3, 0.06)
      print(c, proba(c))
      ```

   b. À quel message correspond ce programme ? Quels nombres affiche-t-il, environ ?
   c. Quelle ligne ajouter avant `print`, si le message contient aussi « cliquez » ?
6. Les limites du filtre.
   a. Le mot « cadeau » a les mêmes fréquences que « gratuit », et les deux mots sont toujours ensemble. Un message contient ces deux mots. Quelle cote le filtre calcule-t-il ? Quelle est la vraie cote ? Quelle hypothèse est fausse ?
   b. Le mot « facture » est dans ~30~ des ~600~ messages utiles, et dans aucun des ~400~ indésirables. Quel est son facteur ? Que devient la cote d'un message qui le contient, quels que soient ses autres mots ?
   c. Pour éviter cela, on fait comme si la boîte contenait en plus quatre messages : un indésirable et un utile avec le mot, un indésirable et un utile sans le mot. Calculer le nouveau facteur de « facture ». Un message contient « gratuit », « urgent », « cliquez » et « facture ». Quelle est maintenant la probabilité qu'il soit indésirable ?
