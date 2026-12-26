Un bassin destiné à l'élevage des truites contient $30\,000$ litres d'eau, régulièrement renouvelée.

Pour vérifier la présence éventuelle de substances polluantes dans le bassin, on procède à des analyses régulières.

On étudie dans les deux parties ci-dessous un cas de contamination de l'eau par une substance polluante à l'aide de deux modèles différents.

Les deux parties sont indépendantes.

**Partie A : modèle discret**

On note $V_n$ le volume, en litre, de la substance polluante présente dans le bassin, $n$ heures après le début du phénomène de pollution. On a ainsi $V_0=0$.

On admet que pour tout entier naturel $n$, $V_{n+1}=0{,}995\,V_n+6$.

1. Calculer $V_1$ et $V_2$.
2. Recopier et compléter le programme ci-dessous pour qu'il renvoie le volume en litre de substance polluante présente dans le bassin après $n$ heures.

   ```python
   def volume(n):
       v = ...
       for k in range(n):
           v = ...
       return v
   ```
3. Montrer par récurrence que pour tout entier naturel $n$, $V_n\leqslant V_{n+1}\leqslant1\,200$.
4. Justifier que la suite $(V_n)$ converge, et calculer sa limite.

**Partie B : modèle continu**

On note $v(t)$ le volume, en litre, de la substance polluante présente dans le bassin à l'instant $t$, en heure.

On admet que la fonction $v$ est définie et dérivable sur l'intervalle $[0\,;\,+\infty[$, et on note $v'$ sa fonction dérivée.

On considère que le phénomène de pollution débute au temps $t=0$ ; ainsi $v(0)=0$.

On admet que la fonction $v$ est solution de l'équation différentielle :

$$(E)\;:\quad y'=-0{,}005\,y+6,$$

où $y$ est une fonction inconnue et où $y'$ est la fonction dérivée de $y$.

1.
   1. Déterminer les solutions de l'équation différentielle $(E)$ sur $[0\,;\,+\infty[$.
   2. Montrer que pour tout réel $t$ appartenant à l'intervalle $[0\,;\,+\infty[$ :

      $$v(t)=1\,200\left(1-\mathrm{e}^{-0{,}005\,t}\right).$$
   3. Calculer la limite de $v$ en $+\infty$.
   4. Déterminer le sens de variation de la fonction $v$ sur l'intervalle $[0\,;\,+\infty[$.
2. Un taux de substance polluante supérieur à 5 % du volume du bassin nécessite un nettoyage complet. Selon ce modèle, le propriétaire devra-t-il procéder à ce nettoyage ?
3. Pour pouvoir dépolluer rapidement le bassin et éviter de lourdes conséquences sur l'élevage, il est préconisé que le volume de la substance polluante ne dépasse pas 50 litres.

   Déterminer la valeur exacte de l'instant au-delà duquel le volume de la substance dépasse 50 litres dans le bassin.

   En donner la valeur en heure et minute, arrondie à la minute.
