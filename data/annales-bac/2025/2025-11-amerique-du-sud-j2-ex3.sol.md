1. Comme $\mathrm{e}^{\ln(4)}=4$ :

   $$\begin{array}{rcl}v_1&=&\ln\left(-1+2\,\mathrm{e}^{\ln(4)}\right)\\
   &=&\ln(-1+2\times4)\\
   &=&\ln(7)\end{array}$$

   et

   $$w_0=-1+\mathrm{e}^{\ln(4)}=-1+4=3.$$
2.
   1. C'est la **formule 2** : `=LN(-1+2*EXP(B2))`.

      Une formule de tableur commence par le signe `=`, ce qui élimine la formule 1. Pour calculer $v_1$ dans la cellule B3, on utilise $v_0$, qui se trouve en B2 et non en A2 : cela élimine la formule 3.
   2. D'après le tableau, la suite $(v_n)$ semble croissante.
   3. On note $\mathcal{P}(n)$ la propriété : $v_n\leqslant v_{n+1}$.
      - **Initialisation.** $v_0=\ln(4)$ et $v_1=\ln(7)$. La fonction $\ln$ est croissante, donc $v_0\leqslant v_1$ : $\mathcal{P}(0)$ est vraie.
      - **Hérédité.** Soit $n$ un entier naturel tel que $\mathcal{P}(n)$ est vraie, c'est-à-dire $v_n\leqslant v_{n+1}$. La fonction exponentielle est croissante, donc :

        $$\mathrm{e}^{v_n}\leqslant\mathrm{e}^{v_{n+1}}$$

        On multiplie par $2$, qui est positif, puis on ajoute $-1$ :

        $$-1+2\,\mathrm{e}^{v_n}\leqslant-1+2\,\mathrm{e}^{v_{n+1}}$$

        Ces deux nombres sont strictement positifs, car la suite $(v_n)$ est bien définie. La fonction $\ln$ est croissante sur $]0\,;\,+\infty[$, donc :

        $$\ln\left(-1+2\,\mathrm{e}^{v_n}\right)\leqslant\ln\left(-1+2\,\mathrm{e}^{v_{n+1}}\right)$$

        c'est-à-dire $v_{n+1}\leqslant v_{n+2}$ : $\mathcal{P}(n+1)$ est vraie.
      - **Conclusion.** Pour tout entier naturel $n,$ $v_n\leqslant v_{n+1}$ : la suite $(v_n)$ est croissante.
3.
   1. Soit $n$ un entier naturel. Comme $\mathrm{e}^{\ln(a)}=a$ pour tout $a>0$ :

      $$\begin{array}{rcl}w_{n+1}&=&-1+\mathrm{e}^{v_{n+1}}\\
      &=&-1+\left(-1+2\,\mathrm{e}^{v_n}\right)\\
      &=&2\left(-1+\mathrm{e}^{v_n}\right)\\
      &=&2w_n\end{array}$$

      La suite $(w_n)$ est géométrique, de raison $2$ et de premier terme $w_0=3$.
   2. Pour tout entier naturel $n$, on a donc $w_n=3\times2^n$. Or $w_n=-1+\mathrm{e}^{v_n}$, donc :

      $$\mathrm{e}^{v_n}=1+w_n=1+3\times2^n$$

      En prenant le logarithme népérien de ces deux nombres strictement positifs :

      $$v_n=\ln\left(1+3\times2^n\right).$$
   3. Comme $2>1$, $\lim\limits_{n\to+\infty}2^n=+\infty$, donc $\lim\limits_{n\to+\infty}\left(1+3\times2^n\right)=+\infty$.

      Or $\lim\limits_{x\to+\infty}\ln(x)=+\infty$. Par composition :

      $$\lim\limits_{n\to+\infty}v_n=+\infty.$$
4. Au départ, `V` vaut $v_0$ et `n` vaut $0$. À chaque tour de boucle, `n` augmente de $1$ et `V` prend la valeur du terme suivant : après chaque tour, `V` contient $v_n$. La boucle s'arrête dès que $v_n\geqslant S$.

   Soit $S$ un nombre réel. Comme $\lim\limits_{n\to+\infty}v_n=+\infty$, il existe un rang à partir duquel tous les termes de la suite sont supérieurs à $S$. La condition `V < S` devient donc fausse après un nombre fini de tours : la boucle s'arrête et l'algorithme renvoie un résultat, quelle que soit la valeur de $S$.

   *Remarque :* dans l'énoncé, `ln` désigne le logarithme népérien. Pour exécuter ce programme en Python, il faut écrire `log` à la place de `ln`.
