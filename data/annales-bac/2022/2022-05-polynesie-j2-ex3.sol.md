1. Le début de l'année 2022 correspond à $n=1$ :

   $$u_1=0{,}008\times40\times(200-40)=51{,}2$$

   Selon ce modèle, la colonie compte environ 51 oiseaux au début de l'année 2022.

2. Soit $x$ un réel de $[0\,;\,100]$. On regroupe tout dans le même membre, puis on factorise par $x$ :

   $$\begin{array}{l}f(x)=x\\
   \iff0{,}008x(200-x)-x=0\\
   \iff x(1{,}6-0{,}008x-1)=0\\
   \iff x(0{,}6-0{,}008x)=0\end{array}$$

   Un produit est nul si, et seulement si, l'un de ses facteurs est nul. Donc $x=0$ ou $x=\dfrac{0{,}6}{0{,}008}=75$. Ces deux nombres appartiennent à $[0\,;\,100]$ : les solutions sont $0$ et $75$.
3.
   1. La fonction $f$ est un polynôme, donc elle est dérivable. En développant, $f(x)=1{,}6x-0{,}008x^2$, donc :

      $$f'(x)=1{,}6-0{,}016x=0{,}016(100-x)$$

      Si $0\leqslant x\leqslant100$, alors $100-x\geqslant0$, donc $f'(x)\geqslant0$, et $f'$ ne s'annule qu'en $100$. La fonction $f$ est donc strictement croissante sur $[0\,;\,100]$.

      Aux bornes, $f(0)=0$ et $f(100)=0{,}008\times100\times100=80$.

      ```variation
      variable: x
      domain: 0, 100

      variation: f(x)
        0: 0, bottom
        100: 80, top
      ```
   2. On note $\mathcal{P}(n)$ la propriété : $0\leqslant u_n\leqslant u_{n+1}\leqslant100.$
      - **Initialisation.** $u_0=40$ et $u_1=51{,}2$. On a bien $0\leqslant u_0\leqslant u_1\leqslant100$ : $\mathcal{P}(0)$ est vraie.
      - **Hérédité.** Soit $n$ un entier naturel tel que $\mathcal{P}(n)$ est vraie, c'est-à-dire $0\leqslant u_n\leqslant u_{n+1}\leqslant100$. La fonction $f$ est croissante sur $[0\,;\,100]$, donc :

        $$f(0)\leqslant f(u_n)\leqslant f(u_{n+1})\leqslant f(100)$$

        c'est-à-dire :

        $$0\leqslant u_{n+1}\leqslant u_{n+2}\leqslant80$$

        Comme $80\leqslant100$, la propriété $\mathcal{P}(n+1)$ est vraie.
      - **Conclusion.** On a $0\leqslant u_n\leqslant u_{n+1}\leqslant100$ pour tout entier naturel $n.$
   3. D'après la question précédente, la suite $(u_n)$ est croissante et majorée par $100$. D'après le théorème de convergence monotone, elle est convergente.
   4. La suite $(u_n)$ est croissante, donc $u_n\geqslant u_0=40$ pour tout $n$. De plus $u_n\leqslant100$, donc $40\leqslant\ell\leqslant100$.

      La fonction $f$ est dérivable, donc continue, sur $[0\,;\,100]$, et $u_{n+1}=f(u_n)$ pour tout $n$. La limite vérifie donc $f(\ell)=\ell$. D'après la question 2, $\ell=0$ ou $\ell=75$. Comme $\ell\geqslant40$ :

      $$\ell=75.$$

      **Interprétation :** selon ce modèle, le nombre d'oiseaux augmente d'année en année et se rapproche de 75 individus.
4. L'appel `seuil(100)` calcule les termes de la suite tant que $u_n<100$. Or, d'après la question 3, la suite $(u_n)$ est croissante et converge vers $75$, donc $u_n\leqslant75$ pour tout entier naturel $n$.

   La condition `u < 100` est donc toujours vraie : la boucle ne s'arrête jamais et la fonction ne renvoie aucune valeur.
