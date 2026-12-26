L'entropie est la moyenne des informations apportées par chaque résultat. Elle est grande quand le résultat est difficile à prévoir.

1. **Limites.** On écrit $p\log_2(p)=\dfrac{p\ln(p)}{\ln(2)}$. Par croissance comparée, $p\ln(p)$ tend vers ~0~ quand ~p~ tend vers ~0~. De plus, ~1-p~ tend vers ~1~, donc $(1-p)\log_2(1-p)$ tend vers $1\times\log_2(1)=0$. Par somme, **~h(p)~ tend vers ~0~ quand ~p~ tend vers ~0~**.

   En remplaçant ~p~ par ~1-p~, les deux termes de ~h(p)~ s'échangent, donc ~h(1-p)=h(p)~. Quand ~p~ tend vers ~1~, ~1-p~ tend vers ~0~. Par composition, **~h(p)~ tend vers ~0~ quand ~p~ tend vers ~1~**.

   **Dérivée.** On a $\ln(2)\times h(p)=-p\ln(p)-(1-p)\ln(1-p)$. La dérivée de $p\ln(p)$ est $\ln(p)+1$, celle de $(1-p)\ln(1-p)$ est $-\ln(1-p)-1$. Donc :

   $$\begin{align*} \ln(2)\times h'(p) &= -\ln(p)-1+\ln(1-p)+1 \\ &= \ln\left(\dfrac{1-p}{p}\right) \end{align*}$$

   **Variations.** Comme $\ln(2)>0$ et ~p>0~, $h'(p)>0$ équivaut à $\dfrac{1-p}{p}>1$, donc à ~1-p>p~, c'est-à-dire $p<\dfrac{1}{2}$. De même, $h'(p)<0$ équivaut à $p>\dfrac{1}{2}$. La fonction ~h~ est strictement croissante sur $\left]0\,;\dfrac{1}{2}\right]$, puis strictement décroissante sur $\left[\dfrac{1}{2}\,;1\right[$. **Son maximum est $h\left(\dfrac{1}{2}\right)=1$.**

   ```courbe
   x: -0.1 ; 1.1
   y: -0.1 ; 1.2
   grille: 0.1 ; 0.2
   h(x) = -(x*ln(x)+(1-x)*ln(1-x))/ln(2) sur ]0 ; 1[   bleu   nom=h
   points: M(0.5 ; 1), T(0.1 ; 0.469)
   taille: moyenne
   description: Courbe de la fonction h entre 0 et 1. Elle part de 0, monte jusqu'au point M(0.5 ; 1), puis redescend vers 0. Elle est symétrique par rapport à la droite d'équation x = 0.5. Le point T a pour coordonnées environ (0.1 ; 0.469).
   ```

   **Les deux pièces.** Le lancer d'une pièce équilibrée a une entropie de **~1~ bit**, la plus grande possible. Pour la pièce truquée, $h(0.1)=-0.1\log_2(0.1)-0.9\log_2(0.9)$, donc **$h(0.1)\approx0.469$ bit** (point ~T~ de la courbe). On s'attend à obtenir pile : le résultat surprend rarement, et chaque lancer apprend moins en moyenne.

2. **L'inégalité.** On pose $f(x)=\ln(x)-x+1$ pour ~x>0~. Alors $f'(x)=\dfrac{1}{x}-1=\dfrac{1-x}{x}$, du signe de ~1-x~ : ~f~ est croissante sur $]0\,;1]$, puis décroissante sur $[1\,;+\infty[$. Son maximum est ~f(1)=0~, donc **$\ln(x)\leqslant x-1$**.

   **L'écart $H-\log_2(n)$.** Pour chaque probabilité $p_i$ :

   $$p_i\log_2\left(\dfrac{1}{np_i}\right)=-p_i\log_2(p_i)-p_i\log_2(n)$$

   On additionne ces ~n~ égalités. La somme des $-p_i\log_2(p_i)$ est ~H~. La somme des $p_i\log_2(n)$ est $\log_2(n)$, car la somme des probabilités est ~1~. On obtient bien l'égalité proposée.

   **La borne.** L'inégalité, avec $x=\dfrac{1}{np_i}$, donne $\ln\left(\dfrac{1}{np_i}\right)\leqslant\dfrac{1}{np_i}-1$. On multiplie par $p_i$ et on divise par $\ln(2)$, qui sont positifs :

   $$p_i\log_2\left(\dfrac{1}{np_i}\right)\leqslant\dfrac{1}{\ln(2)}\left(\dfrac{1}{n}-p_i\right)$$

   On additionne ces ~n~ inégalités. À droite, on obtient :

   $$\dfrac{1}{\ln(2)}\left(n\times\dfrac{1}{n}-1\right)=0$$

   Donc $H-\log_2(n)\leqslant0$, c'est-à-dire **$H\leqslant\log_2(n)$**.

   **L'équiprobabilité.** Si chaque probabilité vaut $\dfrac{1}{n}$, chaque information vaut $-\log_2\left(\dfrac{1}{n}\right)=\log_2(n)$, et leur moyenne aussi : **$H=\log_2(n)$, la borne est atteinte**.

3. On donne les mots les plus courts aux symboles les plus fréquents :

   | Symbole | A | B | C | D |
   | --- | --- | --- | --- | --- |
   | Mot | 0 | 10 | 110 | 111 |

   Aucun mot n'est le début d'un autre. La longueur moyenne est :

   $$\dfrac{1}{2}\times1+\dfrac{1}{4}\times2+\dfrac{1}{8}\times3+\dfrac{1}{8}\times3=1.75$$

   **Ce code utilise ~1.75~ chiffre par symbole en moyenne**, au lieu de ~2~.

   **La borne est atteinte.** Les informations des quatre symboles sont $-\log_2\left(\dfrac{1}{2}\right)=1$, $-\log_2\left(\dfrac{1}{4}\right)=2$ et $-\log_2\left(\dfrac{1}{8}\right)=3$ bits pour C comme pour D. Ce sont exactement les longueurs des mots, donc ~H=1.75~ bit. D'après le résultat admis, **aucun code de ce type ne fait mieux**.
