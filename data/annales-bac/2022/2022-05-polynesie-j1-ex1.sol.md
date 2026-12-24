*Aucune justification n'était demandée. Voici comment trouver chaque réponse.*

1. **Réponse d).**

   La fonction $g$ est de la forme $\ln(u)$, avec $u(x)=x^2+x+1$, strictement positif pour $x>0$. Or $u'(x)=2x+1$ et la dérivée de $\ln(u)$ est $\dfrac{u'}{u}$. On obtient :

   $$g'(x)=\dfrac{2x+1}{x^2+x+1}.$$
2. **Réponse c).**

   On pose $F(x)=x\ln(x)-x$ pour $x>0$ et on dérive :

   $$F'(x)=1\times\ln(x)+x\times\dfrac{1}{x}-1=\ln(x)$$

   La fonction $F$ est donc une primitive de la fonction $\ln$.
3. **Réponse a) : $-\infty$.**

   Quand $n$ tend vers $+\infty$, le quotient est une forme indéterminée. On factorise par $3^n$ au numérateur et par $2^n$ au dénominateur :

   $$a_n=\left(\dfrac{3}{2}\right)^n\times\dfrac{\left(\frac{1}{3}\right)^n-1}{\left(\frac{1}{2}\right)^n+1}$$

   Comme $\dfrac{1}{3}$ et $\dfrac{1}{2}$ sont compris entre $-1$ et $1$, leurs puissances tendent vers $0$ : le second facteur tend vers $-1$.

   Comme $\dfrac{3}{2}>1$, on a $\lim\limits_{n\to+\infty}\left(\dfrac{3}{2}\right)^n=+\infty$. Par produit :

   $$\lim\limits_{n\to+\infty}a_n=-\infty.$$
4. **Réponse d).**

   Une fonction dérivable est convexe sur un intervalle lorsque sa dérivée y est croissante, et concave lorsque sa dérivée y est décroissante. D'après le tableau, $f'$ est décroissante sur $[-2\,;\,0]$ : $f$ est concave sur $[-2\,;\,0]$.

   *Pour les autres réponses :* $f'$ est strictement décroissante sur $[-2\,;\,-1]$, donc $f$ n'y est pas convexe. $f'$ est strictement croissante sur $[0\,;\,1]$, donc $f$ n'y est pas concave. Enfin, $f'$ n'est pas croissante sur $[-1\,;\,2]$ tout entier, puisqu'elle décroît entre $-1$ et $0$.
5. **Réponse c).**

   On lit le signe de $f'$ sur le graphique. La courbe est au-dessus de l'axe des abscisses entre $0$ et $1$ : $f$ est croissante sur $[0\,;\,1]$. Elle est en dessous entre $1$ et $2$, donc $f$ est décroissante sur $[1\,;\,2]$. Donc, sur $[0\,;\,2]$, $f$ admet un maximum en $1$.

   *Pour les autres réponses :* $f$ est croissante sur $[0\,;\,1]$, ce qui écarte la réponse a). Sur $[-1\,;\,0]$, $f'$ est positive, donc $f$ est croissante. Sur $[2\,;\,4]$, $f'$ est négative avant $3$ et positive après : $f$ admet un minimum en $3$, et non un maximum.
6. **Réponse a).**

   On compte les mois dans `m`. Tant que la valeur `v` est inférieure à 200 €, on ajoute un mois et on multiplie la valeur par $1{,}03$. Il faut donc une boucle `while` avec la condition `v < 200`.

   *Pour les autres réponses :*

   – Réponse b) : au départ, `v` vaut $57$, donc la condition `v > 200` est fausse. La boucle ne s'exécute pas et la fonction renvoie $0$.

   – Réponse c) : la fonction renvoie la valeur de l'action après 200 mois, et non un nombre de mois.

   – Réponse d) : sans boucle, le test n'est fait qu'une fois. La fonction renvoie $1$.

   À la calculatrice, la valeur dépasse 200 € au bout de 43 mois.
