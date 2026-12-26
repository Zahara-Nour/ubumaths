*Les deux parties sont indépendantes.*

**Partie A**

Un artisan crée des bonbons au chocolat dont la forme rappelle le profil de la montagne locale comme représenté en Figure 1. La base d'un tel bonbon est modélisée par la surface grisée, définie ci-dessous dans un repère orthonormé d'unité 1 cm (Figure 2).

**Figure 1**

```figure
fenetre: -1.1 ; 2 ; -0.15 ; 1.7
taille: moyenne
description: Figure 1. Le bonbon en perspective. La face avant, gris clair, a le profil d'une montagne : elle monte en pente douce à gauche puis redescend plus vite à droite. Le bonbon s'étend vers l'arrière sur une longueur de 3 cm, marquée par une double flèche.
---
b = polygone(point(0.218, 1.185, visible=faux), point(0.283, 1.221, visible=faux), point(0.349, 1.245, visible=faux), point(0.414, 1.254, visible=faux), point(0.479, 1.244, visible=faux), point(0.544, 1.213, visible=faux), point(0.609, 1.157, visible=faux), point(0.674, 1.07, visible=faux), point(0.739, 0.949, visible=faux), point(0.805, 0.788, visible=faux), point(0.87, 0.581, visible=faux), point(0.935, 0.321, visible=faux), point(1.0, 0.0, visible=faux), point(1.53, 0.34, visible=faux), point(1.465, 0.661, visible=faux), point(1.4, 0.921, visible=faux), point(1.335, 1.128, visible=faux), point(1.269, 1.289, visible=faux), point(1.204, 1.41, visible=faux), point(1.139, 1.497, visible=faux), point(1.074, 1.553, visible=faux), point(1.009, 1.584, visible=faux), point(0.944, 1.594, visible=faux), point(0.879, 1.585, visible=faux), point(0.813, 1.561, visible=faux), point(0.748, 1.525, visible=faux), couleur="noir", remplissage="noir", opacite_fond=0.45, epaisseur=1)
a = polygone(point(-1.0, 0.0, visible=faux), point(-0.917, 0.064, visible=faux), point(-0.833, 0.133, visible=faux), point(-0.75, 0.207, visible=faux), point(-0.667, 0.285, visible=faux), point(-0.583, 0.368, visible=faux), point(-0.5, 0.455, visible=faux), point(-0.417, 0.545, visible=faux), point(-0.333, 0.637, visible=faux), point(-0.25, 0.73, visible=faux), point(-0.167, 0.823, visible=faux), point(-0.083, 0.914, visible=faux), point(0.0, 1.0, visible=faux), point(0.083, 1.079, visible=faux), point(0.167, 1.149, visible=faux), point(0.25, 1.204, visible=faux), point(0.333, 1.241, visible=faux), point(0.417, 1.254, visible=faux), point(0.5, 1.237, visible=faux), point(0.583, 1.182, visible=faux), point(0.667, 1.082, visible=faux), point(0.75, 0.926, visible=faux), point(0.833, 0.703, visible=faux), point(0.917, 0.399, visible=faux), point(1.0, 0.0, visible=faux), couleur="noir", remplissage="gris", opacite_fond=0.35, epaisseur=1)
u = vecteur(0.23, 0.1475, ancre=(1.335, 0.1225), couleur="noir")
v = vecteur(-0.23, -0.1475, ancre=(1.335, 0.1225), couleur="noir")
texte(1.62, 0.02, "3 cm")
```

**Figure 2**

```courbe
x: -1.2 ; 1.4
y: -0.3 ; 1.4
grille: 0.2 ; 0.2
f(x) = (1-x^2)*exp(x) sur [-1 ; 1]   noir   nom=\mathcal{C}_f
aire: f ; -1 ; 1
description: Figure 2. La courbe de f sur [-1 ; 1]. Elle part de l'axe des abscisses en x = -1, coupe l'axe des ordonnées en 1, atteint un maximum d'environ 1,25 vers x = 0,4, puis redescend jusqu'à l'axe des abscisses en x = 1. La surface entre la courbe et l'axe des abscisses est grisée.
```

Cette surface est délimitée par l'axe des abscisses et la représentation graphique notée $\mathcal{C}_f$ de la fonction $f$ définie sur $[-1\,;\,1]$ par :

$$f(x)=\left(1-x^2\right)\mathrm{e}^{x}.$$

L'objectif de cette partie est de calculer le volume de chocolat nécessaire à la fabrication d'un bonbon au chocolat.

1.
   1. Justifier que pour tout $x$ appartenant à l'intervalle $[-1\,;\,1]$ on a $f(x)\geqslant0$.
   2. Montrer à l'aide d'une intégration par parties que :

      $$\int_{-1}^{1}f(x)\,\mathrm{d}x=2\int_{-1}^{1}x\,\mathrm{e}^{x}\,\mathrm{d}x.$$
2. Le volume $V$ de chocolat, en $\text{cm}^3$, nécessaire à la fabrication d'un bonbon est donné par :

   $$V=3\times S$$

   où $S$ est l'aire, en $\text{cm}^2$, de la surface colorée (Figure 2).

   En déduire que ce volume $V$, arrondi à $0{,}1~\text{cm}^3$ près, est égal à $4{,}4~\text{cm}^3$.

**Partie B**

On s'intéresse maintenant au bénéfice réalisé par l'artisan sur la vente de ces bonbons au chocolat en fonction du volume hebdomadaire des ventes.

Ce bénéfice peut être modélisé par la fonction $B$ définie sur l'intervalle $[0{,}01\,;\,+\infty[$ par :

$$B(q)=8q^2(2-3\ln q)-3.$$

Le bénéfice est exprimé en dizaines d'euros et la quantité $q$ en centaines de bonbons.

On admet que la fonction $B$ est dérivable sur $[0{,}01\,;\,+\infty[$. On note $B'$ sa fonction dérivée.

1.
   1. Déterminer $\lim\limits_{q\to+\infty}B(q)$.
   2. Montrer que, pour tout $q\geqslant0{,}01$, $B'(q)=8q(1-6\ln q)$.
   3. Étudier le signe de $B'(q)$, et en déduire le sens de variation de $B$ sur $[0{,}01\,;\,+\infty[$. Dresser le tableau de variation complet de la fonction $B$.
   4. Quel est le bénéfice maximal, à l'euro près, que peut espérer l'artisan ?
2.
   1. Montrer que l'équation $B(q)=10$ admet une unique solution $\beta$ sur l'intervalle $[1{,}2\,;\,+\infty[$.

      Donner une valeur approchée de $\beta$ à $10^{-3}$ près.
   2. On admet que l'équation $B(q)=10$ admet une unique solution $\alpha$ sur $[0{,}01\,;\,1{,}2]$. On donne $\alpha\approx0{,}757$.

      En déduire le nombre minimal et le nombre maximal de bonbons au chocolat à vendre pour réaliser un bénéfice supérieur à 100 euros.
