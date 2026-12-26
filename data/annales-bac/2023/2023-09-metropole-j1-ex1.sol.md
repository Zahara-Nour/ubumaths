*Aucune justification n'était demandée. Voici comment trouver chaque réponse.*

1. **Réponse d).**

   On reconnaît presque la forme $u'\,\mathrm{e}^{u}$, avec $u(x)=x^2-3$ et $u'(x)=2x$ :

   $$f(x)=\dfrac{1}{2}\times2x\,\mathrm{e}^{x^2-3}=\dfrac{1}{2}\,u'(x)\,\mathrm{e}^{u(x)}$$

   Une primitive de $u'\,\mathrm{e}^{u}$ est $\mathrm{e}^{u}$. Une primitive de $f$ est donc définie par $F(x)=\dfrac{1}{2}\,\mathrm{e}^{x^2-3}$.
2. **Réponse c) : géométrique de raison $\mathrm{e}^2$.**

   Pour tout entier naturel $n$ :

   $$\begin{array}{rcl}u_{n+1}&=&\mathrm{e}^{2(n+1)+1}\\
   &=&\mathrm{e}^{2n+1+2}\\
   &=&\mathrm{e}^{2n+1}\times\mathrm{e}^{2}\\
   &=&\mathrm{e}^{2}\,u_n\end{array}$$

   *Les autres réponses sont fausses.* La raison $\mathrm{e}^2$ est strictement supérieure à $1$ et $u_0=\mathrm{e}$ est strictement positif, donc la suite tend vers $+\infty$ : elle ne converge pas vers $\mathrm{e}.$ Elle n'est pas non plus arithmétique, car $u_1-u_0=\mathrm{e}^3-\mathrm{e}$ et $u_2-u_1=\mathrm{e}^2\left(\mathrm{e}^3-\mathrm{e}\right)$ sont différents.
3. **Réponse a) : $u\leqslant10\,000$.**

   La boucle doit continuer tant que le seuil n'est pas dépassé. La condition après `while` est donc le contraire de $u_n>10\,000$, c'est-à-dire $u\leqslant10\,000$. En Python, on écrit `u <= 10000`.

   *Les autres réponses ne conviennent pas.* Avec b) ou c), la condition est fausse dès le départ, car $u=15$ : la fonction renvoie $0$. Avec d), la boucle s'arrête quand $n$ dépasse $10\,000$, sans jamais comparer $u$ au seuil.
4. **Réponse b) : géométrique de raison $1{,}2$.**

   Pour tout entier naturel $n$ :

   $$\begin{array}{rcl}v_{n+1}&=&u_{n+1}+60\\
   &=&1{,}2\,u_n+12+60\\
   &=&1{,}2\,u_n+72\\
   &=&1{,}2\,(u_n+60)\\
   &=&1{,}2\,v_n\end{array}$$

   *Les autres réponses sont fausses.* On calcule $v_0=75$, $v_1=90$ et $v_2=108$ : la suite n'est pas décroissante, et elle n'est pas arithmétique, car on ajoute $15$ puis $18$.
