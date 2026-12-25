Dans un triangle, neuf points remarquables sont toujours sur un même cercle : les milieux des trois côtés, les pieds des trois hauteurs et les milieux des segments qui joignent l'orthocentre ~H~ aux trois sommets.

Dans un repère orthonormé d'origine ~O~, on place $A(0\,;6)$, $B(-2\,;0)$ et $C(6\,;0)$. Les pieds des hauteurs du triangle ~ABC~ sont ~O~ sur $[BC]$, ~K~ sur $[AC]$ et ~L~ sur $[AB]$.

```figure
fenetre: -3 ; 7 ; -1 ; 7
axes: oui
graduations: non
taille: grande
description: Le triangle ABC et ses trois hauteurs, qui se coupent en H. Les pieds des hauteurs sont O sur le côté BC, K sur le côté AC et L sur le côté AB.
---
A = point(0, 6, etiquette="haut-droite")
B = point(-2, 0, etiquette="bas")
C = point(6, 0, etiquette="bas")
polygone(A, B, C, couleur="bleu", epaisseur=2)
O = point(0, 0, etiquette="bas-gauche")
K = point(2, 4, etiquette="haut-droite")
L = point(-1.2, 2.4, etiquette="gauche")
H = point(0, 2, etiquette="aucune")
texte(0.32, 1.45, "H")
segment(A, O, couleur="orange", epaisseur=2)
segment(B, K, couleur="orange", epaisseur=2)
segment(C, L, couleur="orange", epaisseur=2)
angle(C, O, A, marque="carre", couleur="orange")
angle(C, K, B, marque="carre", couleur="orange")
angle(A, L, C, marque="carre", couleur="orange")
```

On note $A'$, $B'$, $C'$ les milieux de $[BC]$, $[AC]$, $[AB]$, et ~U~, ~V~, ~W~ les milieux de $[HA]$, $[HB]$, $[HC]$.

1. Déterminer une équation du cercle $\mathcal{E}$ qui passe par $A'$, $B'$ et $C'$, sous la forme ~x^2+y^2+mx+ny+p=0~. Préciser son centre ~N~ et son rayon.
2. Calculer les coordonnées de ~K~, ~L~ et ~H~, puis vérifier que les neuf points sont sur $\mathcal{E}$.
3. Montrer que $J(2\,;2)$ est le centre du cercle circonscrit au triangle ~ABC~. Comparer les rayons des deux cercles, puis montrer que ~N~ est le milieu de $[HJ]$.
4. Le cas général. On choisit le repère de sorte que $A(0\,;a)$, $B(b\,;0)$ et $C(c\,;0)$, avec $a\neq0$ et $b\neq c$. Le triangle ~ABC~ n'est pas rectangle, donc $b\neq0$ et $c\neq0$. On garde les noms des points. On considère l'ensemble $\mathcal{E}$ des points $M(x\,;y)$ tels que :

   $$x^2+y^2-\dfrac{b+c}{2}x-\dfrac{a^2-bc}{2a}y=0$$

   a. Montrer que l'orthocentre du triangle est $H\left(0\,;-\dfrac{bc}{a}\right)$.
   b. Montrer que $\mathcal{E}$ est un cercle qui contient ~O~, $A'$, $B'$, $C'$, ~U~, ~V~ et ~W~.
   c. Montrer que $[B'V]$ et $[C'W]$ sont des diamètres de $\mathcal{E}$. En déduire que ~K~ et ~L~ appartiennent aussi à $\mathcal{E}$.
