L'objet de cet exercice est l'étude de l'arrêt d'un chariot sur un manège, à partir du moment où il entre dans la zone de freinage en fin de parcours.

On note $t$ le temps écoulé, exprimé en seconde, à partir du moment où le chariot arrive sur la zone de freinage.

On modélise la distance parcourue par le chariot dans la zone de freinage, exprimée en mètre, en fonction de $t$, à l'aide d'une fonction notée $d$ définie sur $[0\,;\,+\infty[$.

On a ainsi $d(0)=0$.

Par ailleurs, on admet que cette fonction $d$ est dérivable sur son ensemble de définition. On note $d'$ sa fonction dérivée.

**Partie A**

Sur la figure (Fig. 2) ci-dessous, on a tracé dans un repère orthonormé :

- la courbe représentative $\mathcal{C}_d$ de la fonction $d$ ;
- la tangente $T$ à la courbe $\mathcal{C}_d$ au point $A$ d'abscisse $4{,}7$ ;
- l'asymptote $\Delta$ à $\mathcal{C}_d$ en $+\infty$.

```courbe
x: -1 ; 17
y: -2 ; 25
grille: 1 ; 1
taille: grande
axes: x = t
d(x) = 205/9-(5*x/3+205/9)*exp(-0.6*x) sur [0 ; 20]   bleu   nom=\mathcal{C}_d
t(x) = 0.9954*x+16.275   rouge   nom=T
asymptotes: y=22.78
points: A(4.7 ; d(4.7))
description: Fig. 2. La courbe de d part de l'origine, monte de plus en plus lentement et se rapproche d'une droite horizontale Delta, un peu en dessous de 23. La tangente T au point A d'abscisse 4,7 et d'ordonnée 21 coupe l'axe des ordonnées un peu au-dessus de 16.
```

*Fig. 2 (l'asymptote $\Delta$ est en pointillés)*

*Dans cette partie, aucune justification n'est attendue.*

Avec la précision que permet le graphique, répondre aux questions ci-dessous.

D'après ce modèle :

1. Au bout de combien de temps le chariot aura-t-il parcouru 15 m dans la zone de freinage ?
2. Quelle longueur minimale doit être prévue pour la zone de freinage ?
3. Que vaut $d'(4{,}7)$ ? Interpréter ce résultat dans le contexte de l'exercice.

**Partie B**

On rappelle que $t$ désigne le temps écoulé, en seconde, à partir du moment où le chariot arrive sur la zone de freinage.

On modélise la vitesse instantanée du chariot, en mètre par seconde ($\mathrm{m}\cdot\mathrm{s}^{-1}$), en fonction de $t$, par une fonction $v$ définie sur $[0\,;\,+\infty[$.

On admet que :

- la fonction $v$ est dérivable sur son ensemble de définition, et on note $v'$ sa fonction dérivée ;
- la fonction $v$ est une solution de l'équation différentielle

  $$(E)\ :\ y'+0{,}6y=\mathrm{e}^{-0{,}6t},$$

  où $y$ est une fonction inconnue et où $y'$ est la fonction dérivée de $y$.

On précise de plus que, lors de son arrivée sur la zone de freinage, la vitesse du chariot est égale à $12\ \mathrm{m}\cdot\mathrm{s}^{-1}$, c'est-à-dire $v(0)=12$.

1.
   1. On considère l'équation différentielle

      $$(E')\ :\ y'+0{,}6y=0.$$

      Déterminer les solutions de l'équation différentielle $(E')$ sur $[0\,;\,+\infty[$.
   2. Soit $g$ la fonction définie sur $[0\,;\,+\infty[$ par $g(t)=t\,\mathrm{e}^{-0{,}6t}$.

      Vérifier que la fonction $g$ est une solution de l'équation différentielle $(E)$.
   3. En déduire les solutions de l'équation différentielle $(E)$ sur $[0\,;\,+\infty[$.
   4. En déduire que pour tout réel $t$ appartenant à l'intervalle $[0\,;\,+\infty[$, on a :

      $$v(t)=(12+t)\,\mathrm{e}^{-0{,}6t}.$$
2. Dans cette question, on étudie la fonction $v$ sur $[0\,;\,+\infty[$.
   1. Montrer que pour tout réel $t\in[0\,;\,+\infty[$,

      $$v'(t)=(-6{,}2-0{,}6t)\,\mathrm{e}^{-0{,}6t}.$$
   2. En admettant que :

      $$v(t)=12\,\mathrm{e}^{-0{,}6t}+\dfrac{1}{0{,}6}\times\dfrac{0{,}6t}{\mathrm{e}^{0{,}6t}},$$

      déterminer la limite de $v$ en $+\infty$.
   3. Étudier le sens de variation de la fonction $v$ et dresser son tableau de variation complet. Justifier.
   4. Montrer que l'équation $v(t)=1$ admet une solution unique $\alpha$, dont on donnera une valeur approchée au dixième.
3. Lorsque la vitesse du chariot est inférieure ou égale à 1 mètre par seconde, un système mécanique se déclenche permettant son arrêt complet. Déterminer au bout de combien de temps ce système entre en action. Justifier.

**Partie C**

On rappelle que pour tout réel $t$ appartenant à l'intervalle $[0\,;\,+\infty[$ :

$$v(t)=(12+t)\,\mathrm{e}^{-0{,}6t}.$$

On admet que pour tout réel $t$ dans l'intervalle $[0\,;\,+\infty[$ :

$$d(t)=\displaystyle\int_0^t v(x)\,\mathrm{d}x.$$

1. À l'aide d'une intégration par parties, montrer que la distance parcourue par le chariot entre les instants $0$ et $t$ est donnée par :

   $$d(t)=\mathrm{e}^{-0{,}6t}\left(-\dfrac{5}{3}t-\dfrac{205}{9}\right)+\dfrac{205}{9}.$$
2. On rappelle que le dispositif d'arrêt se déclenche lorsque la vitesse du chariot est inférieure ou égale à 1 mètre par seconde.

   Déterminer, selon ce modèle, une valeur approchée au centième de la distance parcourue par le chariot dans la zone de freinage avant le déclenchement de ce dispositif.
