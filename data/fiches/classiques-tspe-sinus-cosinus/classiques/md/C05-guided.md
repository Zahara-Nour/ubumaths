Une voiture passe sur une bosse, puis sa caisse monte et descend. À l'instant ~t~, en secondes, l'écart entre la caisse et sa position d'équilibre est, en centimètres :

$$y(t)=10\mathrm{e}^{-0.7t}\cos(2.4t)$$

avec $t\geqslant0$. Un amortisseur réduit ces oscillations. Au bout de combien de temps ne les sent-on plus ?

1. Entre deux courbes.
   a. Montrer que $-10\mathrm{e}^{-0.7t}\leqslant y(t)\leqslant10\mathrm{e}^{-0.7t}$ pour tout $t\geqslant0$. En déduire la limite de $y(t)$ quand ~t~ tend vers $+\infty$.
   b. Pour quelles valeurs de ~t~ a-t-on $y(t)=10\mathrm{e}^{-0.7t}$ ? Montrer que ce sont les multiples entiers de $T=\dfrac{5\pi}{6}$.
   c. Montrer que $y(t+T)=\mathrm{e}^{-0.7T}y(t)$ pour tout $t\geqslant0$. Calculer $\mathrm{e}^{-0.7T}$ au millième près. La fonction ~y~ est-elle périodique ?
2. La dérivée.
   a. Montrer que :

      $$y'(t)=-\mathrm{e}^{-0.7t}\,(7\cos(2.4t)+24\sin(2.4t))$$

   b. Pour tout réel ~\theta~, on pose $N(\theta)=7\cos\theta+24\sin\theta$. Montrer que $N(\theta)>0$ sur $\left[0\,;\dfrac{\pi}{2}\right]$, et que ~N~ est strictement décroissante sur $\left[\dfrac{\pi}{2}\,;\pi\right]$. En déduire que ~N~ s'annule une seule fois sur $[0\,;\pi]$, en un réel noté $\theta_0$, et donner le signe de $N(\theta)$ sur $[0\,;\pi]$.
   c. Montrer que $\cos\theta_0=-\dfrac{24}{25}$ et $\sin\theta_0=\dfrac{7}{25}$. Donner un arrondi de $\theta_0$ au millième.
3. Les variations.
   a. Comparer $N(\theta+\pi)$ et $N(\theta)$. En déduire que, sur $[0\,;T]$, $y'(t)$ s'annule exactement deux fois : en $t_1=\dfrac{\theta_0}{2.4}$ et en $t_2=t_1+\dfrac{T}{2}$.
   b. Dresser le tableau de variations de ~y~ sur $[0\,;T]$, avec des valeurs arrondies au centième.
   c. Le maximum atteint en $t_2$ est-il un point commun à la courbe de ~y~ et à celle de $t\mapsto10\mathrm{e}^{-0.7t}$ ?
4. L'amortissement. On pose $q=\mathrm{e}^{-\frac{7\pi}{24}}$.
   a. Montrer que $y\left(t+\dfrac{T}{2}\right)=-q\,y(t)$ pour tout $t\geqslant0$. Calculer ~q~ au millième près. Que devient la hauteur des oscillations d'un extremum au suivant ?
   b. Trouver un instant à partir duquel l'écart reste inférieur ou égal à ~1~ mm.
5. La distance totale. On note $y_1$, $y_2$, $y_3$… les valeurs successives des extremums, dans l'ordre, à partir de $y_1=y(t_1)$. On admet que $y_{n+1}=-q\,y_n$ pour tout entier $n\geqslant1$.
   a. Quelle distance la caisse parcourt-elle entre l'instant ~0~ et $t_1$ ? Entre $t_1$ et $t_2$ ?
   b. Montrer que la distance parcourue entre l'instant ~0~ et le ~n~-ième extremum est :

      $$10+2\left|y_1\right|\left(1+q+\ldots+q^{n-2}\right)+q^{n-1}\left|y_1\right|$$

      avec $n\geqslant2$. Déterminer sa limite, au dixième près. Commenter.
6. La loi du mouvement. Calculer $y''(t)$, puis vérifier que $y''(t)+1.4y'(t)+6.25y(t)=0$ pour tout $t\geqslant0$. C'est la loi d'un ressort avec frottement.
