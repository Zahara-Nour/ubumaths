Une table carrée a quatre pieds de même longueur, mais le sol est irrégulier : elle est bancale. Suffit-il de la tourner sur place pour la caler ?

Les bouts des pieds sont les sommets, dans cet ordre, d'un carré ~ABCD~ de centre ~O~. On fait tourner la table autour de ~O~. Vu de dessus, les pieds restent sur un cercle. On repère un point de ce cercle par un angle en radians. Quand ~A~ est au point d'angle ~x~, les pieds ~B~, ~C~ et ~D~ sont aux points d'angles $x+\dfrac{\pi}{2}$, $x+\pi$ et $x+\dfrac{3\pi}{2}$.

```figure
fenetre: -1.5 ; 1.5 ; -1.3 ; 1.3
taille: moyenne
description: La table vue de dessus. Les quatre pieds A, B, C, D sont les sommets d'un carré inscrit dans un cercle de centre O. Le pied A est au point d'angle x, mesuré depuis une demi-droite de référence en tirets.
---
O = point(0, 0, etiquette="bas")
cercle(O, 1, couleur="gris")
A = point(0.9063, 0.4226, etiquette="droite")
B = point(-0.4226, 0.9063, etiquette="haut-gauche")
C = point(-0.9063, -0.4226, etiquette="gauche")
D = point(0.4226, -0.9063, etiquette="bas-droite")
polygone(A, B, C, D, couleur="bleu", epaisseur=2)
segment(O, point(1.35, 0, visible=faux), couleur="noir", trait="tirets")
segment(O, A, couleur="orange")
arc(O, rayon=0.4, debut=0, fin=25, couleur="orange")
texte(0.52, 0.12, "x", couleur="orange")
```

Pour tout réel ~x~, on note ~z(x)~ la hauteur du sol, en centimètres, sous le point d'angle ~x~, mesurée à partir d'un niveau de référence. On suppose que ~z~ est continue sur $\mathbb{R}$. Après un tour complet, on retrouve le même point : $z(x+2\pi)=z(x)$ pour tout réel ~x~. Les bosses sont petites : on admet que, même si la table penche un peu, ses pieds restent au-dessus de ces quatre points. La table est **stable** quand ses quatre pieds touchent le sol.

1. Traduire la stabilité.
   a. On suppose que la table est stable. Exprimer de deux façons la hauteur du centre ~O~ du carré, à l'aide de la fonction ~z~. On rappelle que les diagonales d'un carré ont le même milieu.
   b. Pour tout réel ~x~, on pose :

      $$\begin{align*} b(x) &= z(x)+z(x+\pi) \\ &-z\left(x+\dfrac{\pi}{2}\right)-z\left(x+\dfrac{3\pi}{2}\right) \end{align*}$$

      Déduire de la question précédente que, si la table est stable, alors ~b(x)=0~. On admet la réciproque : si ~b(x)=0~, la table est stable.

2. Tourner la table.
   a. Justifier que la fonction ~b~ est continue sur $\mathbb{R}$.
   b. Montrer que, pour tout réel ~x~, $b\left(x+\dfrac{\pi}{2}\right)=-b(x)$.
   c. Démontrer qu'en tournant la table d'un quart de tour au plus, on trouve une position stable.
3. Un exemple. On suppose dans cette question que $z(x)=2\cos(2x)+\cos(x)$ pour tout réel ~x~.
   a. Calculer la hauteur du sol sous chacun des quatre pieds quand ~x=0~. La table est-elle stable dans cette position ?
   b. Montrer que, pour tout réel ~x~, $b(x)=8\cos(2x)$.
   c. De quel angle, compris entre ~0~ et $\dfrac{\pi}{2}$, faut-il tourner la table pour la caler ? Est-elle alors horizontale ?
4. Quand le raisonnement échoue. Le sol forme une marche d'escalier entre deux parties plates, et la marche coupe le cercle. Pourquoi le raisonnement de la question 2) ne s'applique-t-il plus ?
5. Une table rectangulaire. Les bouts des pieds ~A~, ~B~, ~C~ et ~D~ d'une table rectangulaire sont aux points d'angles ~x~, ~x+c~, $x+\pi$ et $x+c+\pi$, où ~c~ est un réel fixé tel que $0<c<\pi$. Pour tout réel ~x~, on pose $s(x)=z(x)+z(x+\pi)$. On admet que la table est stable si et seulement si ~s(x)=s(x+c)~, et que la fonction ~s~ atteint un maximum en un réel ~m~.
   a. Pour quelle valeur de ~c~ la table est-elle carrée ? Montrer que, pour tout réel ~x~, $s(x+\pi)=s(x)$.
   b. Pour tout réel ~x~, on pose ~r(x)=s(x)-s(x+c)~. Calculer ~r(x+c)~. Si $c=\dfrac{\pi}{2}$, montrer que ~r(x+c)=-r(x)~. Pourquoi ce calcul ne permet-il plus de conclure pour les autres valeurs de ~c~ ?
   c. Déterminer le signe de ~r(m)~ et celui de ~r(m-c)~. En déduire qu'on peut aussi caler une table rectangulaire en la tournant.
