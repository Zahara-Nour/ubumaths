*Cet exercice est un questionnaire à choix multiples. Pour chacune des questions suivantes, une seule des quatre réponses proposées est exacte. Une réponse fausse, une réponse multiple ou l'absence de réponse à une question ne rapporte ni n'enlève de point.*

*Pour répondre, indiquer sur la copie le numéro de la question et la lettre de la réponse choisie. Aucune justification n'est demandée.*

1. On considère les suites $(u_n)$ et $(v_n)$ telles que, pour tout entier naturel $n,$

   $$u_n=1-\left(\dfrac{1}{4}\right)^n\quad\text{et}\quad v_n=1+\left(\dfrac{1}{4}\right)^n.$$

   On considère de plus une suite $(w_n)$ qui, pour tout entier naturel $n,$ vérifie $u_n\leqslant w_n\leqslant v_n.$

   On peut affirmer que :
   1. Les suites $(u_n)$ et $(v_n)$ sont géométriques.
   2. La suite $(w_n)$ converge vers $1.$
   3. La suite $(u_n)$ est minorée par $1.$
   4. La suite $(w_n)$ est croissante.
2. On considère la fonction $f$ définie sur $\mathbb{R}$ par : $f(x)=x\,\mathrm{e}^{x^2}.$

   La fonction dérivée de $f$ est la fonction $f'$ définie sur $\mathbb{R}$ par :
   1. $f'(x)=2x\,\mathrm{e}^{x^2}$
   2. $f'(x)=(1+2x)\,\mathrm{e}^{x^2}$
   3. $f'(x)=\left(1+2x^2\right)\mathrm{e}^{x^2}$
   4. $f'(x)=\left(2+x^2\right)\mathrm{e}^{x^2}$
3. Que vaut $\lim\limits_{x\to+\infty}\dfrac{x^2-1}{2x^2-2x+1}$ ?
   1. $-1$
   2. $0$
   3. $\dfrac{1}{2}$
   4. $+\infty$
4. On considère une fonction $h$ continue sur l'intervalle $[-1\,;\,1]$ telle que

   $$h(-1)=0\qquad h(0)=2\qquad h(1)=0.$$

   On peut affirmer que :
   1. La fonction $h$ est croissante sur l'intervalle $[-1\,;\,0].$
   2. La fonction $h$ est positive sur l'intervalle $[-1\,;\,1].$
   3. Il existe au moins un nombre réel $a$ dans l'intervalle $[0\,;\,1]$ tel que $h(a)=1.$
   4. L'équation $h(x)=1$ admet exactement deux solutions dans l'intervalle $[-1\,;\,1].$
5. On suppose que $g$ est une fonction dérivable sur l'intervalle $[-4\,;\,4].$ On donne ci-dessous la représentation graphique de sa fonction dérivée $g'.$

   ```figure
   fenetre: -4.5 ; 4.5 ; -1.4 ; 3.5
   taille: grande
   axes: oui
   grille: 1 ; 1
   graduations: non
   description: Courbe de la fonction dérivée g′ sur [−4 ; 4]. Elle part du point (−4 ; 0), monte jusqu'au point (−2 ; 3), descend, coupe l'axe des abscisses en 0, atteint son point le plus bas (1 ; −1), remonte, coupe l'axe des abscisses en 2, monte jusqu'à environ 2,25 pour x = 3,5, puis redescend jusqu'au point (4 ; 2).
   ---
   pour k de 0 a 39:
       a = -4 + 0.1 * k
       b = a + 0.1
       U = point(a, -0.75 * a * (a + 4), visible=faux)
       V = point(b, -0.75 * b * (b + 4), visible=faux)
       c = segment(U, V, couleur="rouge")
   pour k de 0 a 9:
       a = 0.1 * k
       b = a + 0.1
       U = point(a, (1 - a)^3 - 1, visible=faux)
       V = point(b, (1 - b)^3 - 1, visible=faux)
       c = segment(U, V, couleur="rouge")
   pour k de 0 a 9:
       a = 1 + 0.1 * k
       b = a + 0.1
       U = point(a, (a - 1)^3 - 1, visible=faux)
       V = point(b, (b - 1)^3 - 1, visible=faux)
       c = segment(U, V, couleur="rouge")
   pour k de 0 a 19:
       a = 2 + 0.1 * k
       b = a + 0.1
       U = point(a, (a - 2) * (5 - a), visible=faux)
       V = point(b, (b - 2) * (5 - b), visible=faux)
       c = segment(U, V, couleur="rouge")
   P = point(-4, 0, etiquette="aucune")
   Q = point(-2, 3, etiquette="aucune")
   R = point(0, 0, etiquette="aucune")
   S = point(1, -1, etiquette="aucune")
   T = point(2, 0, etiquette="aucune")
   W = point(4, 2, etiquette="aucune")
   texte(-4, -0.35, "−4")
   texte(-3, -0.35, "−3")
   texte(-2, -0.35, "−2")
   texte(-1, -0.35, "−1")
   texte(1, 0.35, "1")
   texte(2.15, -0.35, "2")
   texte(3, -0.35, "3")
   texte(4, -0.35, "4")
   texte(-0.4, -1, "−1")
   texte(0.3, 1, "1")
   texte(0.3, 2, "2")
   texte(0.3, 3, "3")
   texte(-3.6, 2.5, "𝒞", couleur="rouge")
   texte(-3.3, 2.35, "g′", couleur="rouge")
   ```

   On peut affirmer que :
   1. $g$ admet un maximum en $-2.$
   2. $g$ est croissante sur l'intervalle $[1\,;\,2].$
   3. $g$ est convexe sur l'intervalle $[1\,;\,2].$
   4. $g$ admet un minimum en $0.$
