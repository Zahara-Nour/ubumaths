*Cet exercice est un questionnaire à choix multiples. Pour chacune des questions suivantes, une seule des quatre réponses proposées est exacte. Une réponse fausse, une réponse multiple ou l'absence de réponse à une question ne rapporte ni n'enlève de point. Pour répondre, indiquer sur la copie le numéro de la question et la lettre de la réponse choisie. Aucune justification n'est demandée.*

Le graphique ci-dessous donne la représentation graphique $\mathcal{C}_f$ dans un repère orthogonal d'une fonction $f$ définie et dérivable sur $\mathbb{R}$.

On notera $f'$ la fonction dérivée de $f$.

On donne les points $A$ de coordonnées $(0\,;\,5)$ et $B$ de coordonnées $(1\,;\,20)$. Le point $C$ est le point de la courbe $\mathcal{C}_f$ ayant pour abscisse $-2{,}5$. La droite $(AB)$ est la tangente à la courbe $\mathcal{C}_f$ au point $A$.

Les questions **1** à **3** se rapportent à cette même fonction $f$.

```figure
fenetre: -5.2 ; 1.6 ; -0.8 ; 4.4
taille: grande
axes: oui
grille: 1
graduations: non
description: Courbe d'une fonction f, dans un repère gradué de 1 en 1 en abscisse et de 5 en 5 en ordonnée. À gauche, elle est juste sous l'axe des abscisses et descend lentement, en passant par le point C d'abscisse −2,5, jusqu'à un creux entre −2 et −1. Elle remonte ensuite, coupe l'axe des abscisses entre −1 et 0, passe par A(0 ; 5) et monte de plus en plus vite. La tangente en A, en tirets, passe par B(1 ; 20). La tangente en C, en tirets aussi, traverse la courbe en C.
---
t1 = segment(point(-0.58, -0.74, visible=faux), point(1, 4, visible=faux), couleur="bleu", trait="tirets")
t2 = segment(point(-5.2, 0.115, visible=faux), point(0, -0.739, visible=faux), couleur="bleu", trait="tirets")
pour k de 0 a 58:
    a = -5.2 + 0.1 * k
    b = a + 0.1
    U = point(a, (2 * a + 1) * exp(a), visible=faux)
    V = point(b, (2 * b + 1) * exp(b), visible=faux)
    c = segment(U, V, couleur="rouge")
A = point(0, 1, etiquette="aucune", couleur="noir")
B = point(1, 4, etiquette="aucune", couleur="noir")
C = point(-2.5, -0.328, etiquette="aucune", couleur="noir")
texte(0.22, 0.95, "A")
texte(1.22, 4, "B")
texte(-2.5, -0.58, "C")
texte(0.28, 3.55, "𝒞", couleur="rouge", ancre="droite")
texte(0.34, 3.47, "f", couleur="rouge")
texte(-5, -0.2, "−5", ancre="haut")
texte(-4, 0.06, "−4", ancre="bas")
texte(-3, 0.06, "−3", ancre="bas")
texte(-2, 0.06, "−2", ancre="bas")
texte(-1, 0.06, "−1", ancre="bas")
texte(1, -0.06, "1", ancre="haut")
texte(-0.08, 1, "5", ancre="droite")
texte(-0.08, 2, "10", ancre="droite")
texte(-0.08, 3, "15", ancre="droite")
texte(-0.08, 4, "20", ancre="droite")
```

1. On peut affirmer que :
   1. $f'(-0{,}5)=0$
   2. si $x\in\,]{-}\infty\,;\,-0{,}5[$, alors $f'(x)<0$
   3. $f'(0)=15$
   4. la fonction dérivée $f'$ ne change pas de signe sur $\mathbb{R}$.
2. On admet que la fonction $f$ représentée ci-dessus est définie sur $\mathbb{R}$ par $f(x)=(ax+b)\,\mathrm{e}^{x}$, où $a$ et $b$ sont deux nombres réels et que sa courbe coupe l'axe des abscisses en son point de coordonnées $(-0{,}5\,;\,0)$.

   On peut affirmer que :
   1. $a=10$ et $b=5$
   2. $a=2{,}5$ et $b=-0{,}5$
   3. $a=-1{,}5$ et $b=5$
   4. $a=0$ et $b=5$
3. On admet que la dérivée seconde de la fonction $f$ est définie sur $\mathbb{R}$ par :

   $$f''(x)=(10x+25)\,\mathrm{e}^{x}.$$

   On peut affirmer que :
   1. La fonction $f$ est convexe sur $\mathbb{R}$
   2. La fonction $f$ est concave sur $\mathbb{R}$
   3. Le point $C$ est l'unique point d'inflexion de $\mathcal{C}_f$
   4. $\mathcal{C}_f$ n'admet pas de point d'inflexion
4. On considère deux suites $(U_n)$ et $(V_n)$ définies sur $\mathbb{N}$ telles que :

   – pour tout entier naturel $n$, $U_n\leqslant V_n$ ;

   – $\lim\limits_{n\to+\infty}V_n=2$.

   On peut affirmer que :
   1. la suite $(U_n)$ converge
   2. pour tout entier naturel $n$, $V_n\leqslant2$
   3. la suite $(U_n)$ diverge
   4. la suite $(U_n)$ est majorée
