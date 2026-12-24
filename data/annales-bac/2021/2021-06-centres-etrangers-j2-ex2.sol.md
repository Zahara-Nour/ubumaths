**Partie A - Modélisation à l'aide d'une suite**

1.
   1. Au 1er janvier 2020, il y a $10\,560$ panneaux, donc $u_0=10\,560$.

      Chaque année, $2\,\%$ des panneaux sont retirés : il en reste $98\,\%$, soit $0{,}98u_n$. On installe ensuite $250$ nouveaux panneaux. Le nombre de panneaux au 1er janvier suivant est donc bien $u_{n+1}=0{,}98u_n+250.$
   2. À la calculatrice, on obtient $u_{67}\approx11\,998{,}9$ et $u_{68}\approx12\,008{,}9$. Les termes précédents sont tous inférieurs à $12\,000$.

      Le nombre de panneaux sera strictement supérieur à $12\,000$ au bout de **68 ans**.
   3. On calcule les termes de la suite tant que le nombre de panneaux n'a pas dépassé $12\,000$ :

      ```python
      u = 10560
      n = 0
      while u <= 12000:
          u = 0.98*u + 250
          n = n + 1
      ```

      À la fin de l'exécution, `n` contient la valeur $68$.
2. On note $\mathcal{P}(n)$ la propriété : $u_n\leqslant12\,500$.
   - **Initialisation.** $u_0=10\,560$ et $10\,560\leqslant12\,500$, donc $\mathcal{P}(0)$ est vraie.
   - **Hérédité.** Soit $n$ un entier naturel tel que $\mathcal{P}(n)$ est vraie, c'est-à-dire $u_n\leqslant12\,500$. On multiplie par $0{,}98$, qui est positif, puis on ajoute $250$ :

     $$\begin{array}{rcl}0{,}98u_n&\leqslant&12\,250\\
     0{,}98u_n+250&\leqslant&12\,500\end{array}$$

     Donc $u_{n+1}\leqslant12\,500$ : $\mathcal{P}(n+1)$ est vraie.
   - **Conclusion.** Pour tout entier naturel $n$, $u_n\leqslant12\,500$.
3. Soit $n$ un entier naturel. On étudie le signe de $u_{n+1}-u_n$ :

   $$\begin{array}{rcl}u_{n+1}-u_n&=&0{,}98u_n+250-u_n\\
   &=&250-0{,}02u_n\end{array}$$

   D'après la question 2, $u_n\leqslant12\,500$, donc $0{,}02u_n\leqslant250$. Ainsi $u_{n+1}-u_n\geqslant0$ : la suite $(u_n)$ est croissante.
4. La suite $(u_n)$ est croissante et majorée par $12\,500$. Toute suite croissante et majorée converge, donc la suite $(u_n)$ converge.
5.
   1. Soit $n$ un entier naturel. On exprime $v_{n+1}$ en fonction de $v_n$ :

      $$\begin{array}{rcl}v_{n+1}&=&u_{n+1}-12\,500\\
      &=&0{,}98u_n+250-12\,500\\
      &=&0{,}98u_n-12\,250\end{array}$$

      Or $u_n=v_n+12\,500$, donc :

      $$\begin{array}{rcl}v_{n+1}&=&0{,}98(v_n+12\,500)-12\,250\\
      &=&0{,}98v_n+12\,250-12\,250\\
      &=&0{,}98v_n\end{array}$$

      La suite $(v_n)$ est donc géométrique de raison $0{,}98$. Son premier terme est $v_0=10\,560-12\,500=-1\,940.$
   2. Pour tout entier naturel $n$ :

      $$v_n=v_0\times0{,}98^n=-1\,940\times0{,}98^n.$$
   3. Comme $u_n=v_n+12\,500$, pour tout entier naturel $n$ :

      $$u_n=12\,500-1\,940\times0{,}98^n.$$
   4. Comme $-1<0{,}98<1$, on a $\lim\limits_{n\to+\infty}0{,}98^n=0$. Par produit, puis par somme, on obtient :

      $$\lim\limits_{n\to+\infty}u_n=12\,500.$$

      **Interprétation :** d'après ce modèle, le nombre de panneaux solaires augmente et se rapproche de $12\,500$ au fil des années, sans jamais dépasser ce nombre.

**Partie B - Modélisation à l'aide d'une fonction**

1. La fonction $f$ est dérivable sur $[0\,;\,+\infty[$. La dérivée de $\mathrm{e}^u$ est $u'\,\mathrm{e}^u$, avec ici $u(x)=-0{,}02x+1{,}4$ et $u'(x)=-0{,}02$. Pour tout $x\geqslant0$ :

   $$\begin{array}{rcl}f'(x)&=&-500\times(-0{,}02)\,\mathrm{e}^{-0{,}02x+1{,}4}\\
   &=&10\,\mathrm{e}^{-0{,}02x+1{,}4}\end{array}$$

   Une exponentielle est strictement positive, donc $f'(x)>0$ : la fonction $f$ est strictement croissante sur $[0\,;\,+\infty[$.
2. On a $\lim\limits_{x\to+\infty}(-0{,}02x+1{,}4)=-\infty$ et $\lim\limits_{X\to-\infty}\mathrm{e}^X=0$. Par composition, $\lim\limits_{x\to+\infty}\mathrm{e}^{-0{,}02x+1{,}4}=0$. Donc :

   $$\lim\limits_{x\to+\infty}f(x)=12\,500.$$
3. On résout l'inéquation $f(x)>12\,000$ :

   $$\begin{array}{l}12\,500-500\,\mathrm{e}^{-0{,}02x+1{,}4}>12\,000\\
   -500\,\mathrm{e}^{-0{,}02x+1{,}4}>-500\\
   \mathrm{e}^{-0{,}02x+1{,}4}<1\end{array}$$

   Le sens change à la dernière ligne, car on divise par $-500$, qui est négatif. Or $1=\mathrm{e}^0$ et la fonction exponentielle est strictement croissante. L'inéquation équivaut donc à :

   $$\begin{array}{l}-0{,}02x+1{,}4<0\\
   0{,}02x>1{,}4\\
   x>70\end{array}$$

   Avec ce modèle, le nombre de panneaux vaut exactement $12\,000$ au bout de $70$ ans, et il dépasse $12\,000$ dès que **plus de 70 ans** se sont écoulés, c'est-à-dire après le 1er janvier 2090.
