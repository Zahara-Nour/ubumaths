*Aucune justification n'était demandée. Voici comment trouver chaque réponse.*

1. **Réponse b) : $(b_n)$ est géométrique.**

   Pour tout entier naturel $n$ :

   $$\begin{array}{rcl}b_{n+1}&=&a_{n+1}-2\\
   &=&0{,}5\,a_n+1-2\\
   &=&0{,}5\,(a_n-2)\end{array}$$

   Donc $b_{n+1}=0{,}5\,b_n$ : la suite $(b_n)$ est géométrique de raison $0{,}5.$

   *Pour les autres réponses :* $a_0=1,$ $a_1=1{,}5$ et $a_2=1{,}75.$ Les différences $0{,}5$ et $0{,}25$ ne sont pas égales, donc $(a_n)$ n'est pas arithmétique, et $(b_n)$ non plus, car elle a les mêmes différences. Les quotients $\tfrac{1{,}5}{1}=1{,}5$ et $\tfrac{1{,}75}{1{,}5}\approx1{,}17$ ne sont pas égaux, donc $(a_n)$ n'est pas géométrique.
2. **Réponse c) : $\dfrac{u_2}{v_2}=1{,}75.$**

   On calcule les premiers termes :

   – $u_1=2+3\times1=5$ et $v_1=2+1=3$ ;

   – $u_2=5+3\times3=14$ et $v_2=5+3=8.$

   Donc $\dfrac{u_2}{v_2}=\dfrac{14}{8}=1{,}75.$

   *Pour les autres réponses :* a) donne les valeurs de $u_1$ et $v_1.$ Pour b), $14^2-3\times8^2=196-192=4,$ alors que $-2^2=-4.$ Pour d), $5u_1=25$ et $3v_1=9.$
3. **Réponse d) : $u_{10}$ et $v_{10}.$**

   Au départ, `u` et `v` contiennent $u_0$ et $v_0.$ À chaque passage dans la boucle, ces variables passent d'un terme au suivant : `c` garde l'ancienne valeur de `u`, qui sert à calculer la nouvelle valeur de `v`.

   Avec `range(1,11)`, la variable `k` va de $1$ à $10$ : il y a $10$ passages. Le programme renvoie donc $u_{10}$ et $v_{10}.$ L'instruction `return` est après la boucle : seules les dernières valeurs sont renvoyées.
4. **Réponse b) : convexe sur $[-4\,;\,0].$**

   Attention, la courbe donnée est celle de $f'.$ La fonction $f$ est convexe sur les intervalles où $f'$ est croissante. Or $\mathcal{C}'$ monte entre $-4$ et $0,$ puis descend entre $0$ et $2.$

   Donc $f$ est convexe sur $[-4\,;\,0]$ et concave sur $[0\,;\,2].$ Sur $[-2\,;\,1],$ elle n'est ni convexe, ni concave.
5. **Réponse d) : $f''(1)=-5.$**

   Le nombre $f''(1)$ est la dérivée de $f'$ en $1.$ C'est donc le coefficient directeur de la tangente à $\mathcal{C}'$ au point $B$ d'abscisse $1,$ c'est-à-dire de la droite $(BC)$ :

   $$f''(1)=\dfrac{y_C-y_B}{x_C-x_B}=\dfrac{5-0}{0-1}=-5.$$

   *Pour les autres réponses :* $B(1\,;\,0)$ est un point de $\mathcal{C}',$ donc $f'(1)=0$ : a) et b) sont fausses. Comme $f''(1)$ est négatif, c) est fausse.
6. **Réponse b) : $F(x)=\left(x^2-2x+3\right)\mathrm{e}^x-2.$**

   On dérive un produit. Pour tout réel $x$ :

   $$\begin{array}{rcl}F'(x)&=&(2x-2)\,\mathrm{e}^x+\left(x^2-2x+3\right)\mathrm{e}^x\\
   &=&\left(x^2+1\right)\mathrm{e}^x\end{array}$$

   Donc $F'=f$ : $F$ est une primitive de $f.$ De plus, $F(0)=3\,\mathrm{e}^0-2=1.$

   *Pour les autres réponses :* a) est aussi une primitive de $f,$ mais elle vaut $3$ en $0.$ Pour c) et d), la dérivée est $\left(x^2+1+\tfrac{1}{3}x^3+x\right)\mathrm{e}^x$ : ce n'est pas $f(x).$
