**Partie A**

1. Un mois après mai 2020, $85\,\%$ des $200$ télétravailleurs continuent et $450$ autres les rejoignent :

   $$a_1=0{,}85\times200+450=620.$$
2. Soit $n$ un entier naturel. Le $n\text{-ième}$ mois, $a_n$ collaborateurs sont en télétravail. Le mois suivant :
   - $85\,\%$ d'entre eux continuent, ce qui fait $0{,}85a_n$ collaborateurs ;
   - $450$ collaborateurs supplémentaires choisissent le télétravail.

   Donc $a_{n+1}=0{,}85a_n+450.$
3.
   1. Soit $n$ un entier naturel. On exprime $v_{n+1}$ en fonction de $v_n$ :

      $$\begin{array}{rcl}v_{n+1}&=&a_{n+1}-3\,000\\
      &=&0{,}85a_n+450-3\,000\\
      &=&0{,}85a_n-2\,550\end{array}$$

      Or $a_n=v_n+3\,000$, donc :

      $$\begin{array}{rcl}v_{n+1}&=&0{,}85(v_n+3\,000)-2\,550\\
      &=&0{,}85v_n+2\,550-2\,550\\
      &=&0{,}85v_n\end{array}$$

      La suite $(v_n)$ est donc géométrique de raison $0{,}85$.
   2. Le premier terme est $v_0=a_0-3\,000=200-3\,000=-2\,800$. Donc, pour tout entier naturel $n$ :

      $$v_n=v_0\times0{,}85^n=-2\,800\times0{,}85^n.$$
   3. Comme $v_n=a_n-3\,000$, on a $a_n=v_n+3\,000$. Donc, pour tout entier naturel $n$ :

      $$a_n=-2\,800\times0{,}85^n+3\,000.$$
4. On cherche le plus petit entier naturel $n$ tel que $a_n>2\,500$ :

   $$\begin{array}{rcl}a_n>2\,500&\iff&-2\,800\times0{,}85^n>-500\\
   &\iff&0{,}85^n<\tfrac{500}{2\,800}\\
   &\iff&0{,}85^n<\tfrac{5}{28}\end{array}$$

   Le sens change à la deuxième ligne, car on divise par $-2\,800$, qui est négatif.

   La fonction $\ln$ est strictement croissante, donc l'inégalité équivaut à $n\ln(0{,}85)<\ln\left(\tfrac{5}{28}\right).$ On divise par $\ln(0{,}85)$, qui est négatif : le sens change encore.

   $$n>\dfrac{\ln\left(\tfrac{5}{28}\right)}{\ln(0{,}85)}\quad\text{avec}\quad\dfrac{\ln\left(\tfrac{5}{28}\right)}{\ln(0{,}85)}\approx10{,}6$$

   Le plus petit entier qui convient est $n=11$. Le nombre de télétravailleurs dépasse strictement $2\,500$ au bout de **11 mois**.

   *Vérification :* $a_{10}\approx2\,449$ et $a_{11}\approx2\,531.$

**Partie B**

1. La fonction $f$ est un quotient de fonctions dérivables sur $[0\,;\,+\infty[$, dont le dénominateur $x+2$ ne s'annule pas sur cet intervalle. Elle est donc dérivable, et pour tout $x\geqslant0$ :

   $$\begin{array}{rcl}f'(x)&=&\dfrac{5(x+2)-(5x+4)\times1}{(x+2)^2}\\
   \;\\
   &=&\dfrac{6}{(x+2)^2}\end{array}$$

   Comme $6>0$ et $(x+2)^2>0$, on a $f'(x)>0.$ La fonction $f$ est donc strictement croissante sur $[0\,;\,+\infty[$.
2.
   1. On remarque que $u_{n+1}=f(u_n)$ pour tout entier naturel $n$. On note $\mathcal{P}(n)$ la propriété : $0\leqslant u_n\leqslant u_{n+1}\leqslant4$.
      - **Initialisation.** $u_0=1$ et $u_1=\dfrac{5\times1+4}{1+2}=3$. Comme $0\leqslant1\leqslant3\leqslant4$, $\mathcal{P}(0)$ est vraie.
      - **Hérédité.** Soit $n$ un entier naturel tel que $\mathcal{P}(n)$ est vraie, c'est-à-dire $0\leqslant u_n\leqslant u_{n+1}\leqslant4$. La fonction $f$ est croissante sur $[0\,;\,+\infty[$, donc :

        $$f(0)\leqslant f(u_n)\leqslant f(u_{n+1})\leqslant f(4)$$

        Or $f(0)=\dfrac{4}{2}=2$ et $f(4)=\dfrac{24}{6}=4$. On obtient $2\leqslant u_{n+1}\leqslant u_{n+2}\leqslant4$, et comme $0\leqslant2$, $\mathcal{P}(n+1)$ est vraie.
      - **Conclusion.** Pour tout entier naturel $n,$ $0\leqslant u_n\leqslant u_{n+1}\leqslant4$.
   2. Pour tout entier naturel $n$, $u_n\leqslant u_{n+1}$ : la suite $(u_n)$ est croissante. De plus, elle est majorée par $4$, car $u_n\leqslant4$ pour tout $n$.

      Toute suite croissante et majorée converge, donc la suite $(u_n)$ est convergente.
3. Comme $-1<\dfrac{1}{2}<1$, on a $\lim\limits_{n\to+\infty}\left(\dfrac{1}{2}\right)^n=0$, donc $\lim\limits_{n\to+\infty}3\times\left(\dfrac{1}{2}\right)^n=0$.

   La suite $(4-u_n)$ est encadrée par $0$ et par une suite qui tend vers $0$. D'après le théorème des gendarmes, $\lim\limits_{n\to+\infty}(4-u_n)=0$, donc :

   $$\lim\limits_{n\to+\infty}u_n=4.$$

   **Interprétation :** $u_n$ est exprimé en milliers. D'après ce modèle, le nombre de collaborateurs satisfaits par la mesure se rapproche de $4\,000$ au fil des mois.
