Dans un triangle, neuf points remarquables sont toujours sur un même cercle. On le vérifie sur un exemple, puis on le démontre pour tous les triangles non rectangles.

Dans un repère orthonormé d'origine ~O~, on place $A(0\,;6)$, $B(-2\,;0)$ et $C(6\,;0)$. Les hauteurs du triangle ~ABC~ se coupent en ~H~. Leurs pieds sont ~O~ sur $[BC]$, ~K~ sur $[AC]$ et ~L~ sur $[AB]$.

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

**Partie 1 : un exemple**

1. Le cercle des milieux.
   a. Calculer les coordonnées des milieux $A'$ de $[BC]$, $B'$ de $[AC]$ et $C'$ de $[AB]$.
   b. Une équation du cercle $\mathcal{E}$ qui passe par $A'$, $B'$ et $C'$ s'écrit ~x^2+y^2+mx+ny+p=0~. Écrire les trois équations vérifiées par ~m~, ~n~ et ~p~, puis déterminer ces trois nombres.
   c. Déterminer le centre ~N~ et le rayon de $\mathcal{E}$.
2. Les pieds des hauteurs.
   a. Déterminer une équation de la droite ~(AC)~ et une équation de la hauteur issue de ~B~. En déduire les coordonnées de ~K~.
   b. Déterminer de même une équation de la droite ~(AB)~, une équation de la hauteur issue de ~C~, puis les coordonnées de ~L~.
   c. Vérifier que les points ~O~, ~K~ et ~L~ appartiennent à $\mathcal{E}$.
3. L'orthocentre.
   a. Vérifier que le point ~H~ a pour coordonnées $(0\,;2)$.
   b. Calculer les coordonnées des milieux ~U~ de $[HA]$, ~V~ de $[HB]$ et ~W~ de $[HC]$. Vérifier que ces trois points appartiennent à $\mathcal{E}$.
4. Le cercle circonscrit.
   a. Montrer que le point $J(2\,;2)$ est le centre du cercle circonscrit au triangle ~ABC~. Calculer le rayon de ce cercle et le comparer à celui de $\mathcal{E}$.
   b. Montrer que ~N~ est le milieu de $[HJ]$.

**Partie 2 : tous les triangles non rectangles**

On choisit le repère de sorte que ~B~ et ~C~ soient sur l'axe des abscisses et ~A~ sur l'axe des ordonnées : $A(0\,;a)$, $B(b\,;0)$ et $C(c\,;0)$, avec $a\neq0$ et $b\neq c$. Le pied de la hauteur issue de ~A~ est donc ~O~. Le triangle n'est pas rectangle, donc $b\neq0$ et $c\neq0$. On garde les noms des points de la partie 1.

5. L'orthocentre. Montrer que le point $H\left(0\,;-\dfrac{bc}{a}\right)$ appartient aux trois hauteurs du triangle.
6. Le cercle. On considère l'ensemble $\mathcal{E}$ des points $M(x\,;y)$ tels que :

   $$x^2+y^2-\dfrac{b+c}{2}x-\dfrac{a^2-bc}{2a}y=0$$

   a. Montrer que $\mathcal{E}$ contient ~O~ et les milieux $A'$, $B'$ et $C'$ des côtés.
   b. En déduire que $\mathcal{E}$ est un cercle, de centre $N\left(\dfrac{b+c}{4}\,;\dfrac{a^2-bc}{4a}\right)$.
   c. Montrer que $\mathcal{E}$ contient les milieux ~U~, ~V~ et ~W~ de $[HA]$, $[HB]$ et $[HC]$.
7. Les deux derniers points.
   a. Montrer que ~N~ est le milieu de $[B'V]$. Que représente alors $[B'V]$ pour le cercle $\mathcal{E}$ ?
   b. Justifier que $\overrightarrow{KB'}\cdot\overrightarrow{KV}=0$. En déduire que ~K~ appartient à $\mathcal{E}$.
   c. Montrer de même que ~L~ appartient à $\mathcal{E}$, puis conclure.
8. Contrôle : avec ~a=6~, ~b=-2~ et ~c=6~, retrouver l'équation de la question 1) b).
