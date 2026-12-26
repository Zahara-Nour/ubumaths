Un câble est suspendu entre deux poteaux de même hauteur, distants de ~20~ m. La courbe qu'il dessine sous son propre poids s'appelle une **chaînette**. On choisit un repère dont l'unité représente ~10~ m sur les deux axes : le sol est la droite d'équation ~y=0~ et les poteaux sont en ~x=-1~ et ~x=1~.

```figure
fenetre: -1.5 ; 1.5 ; -0.3 ; 1.7
taille: moyenne
description: Deux poteaux verticaux de même hauteur sont plantés dans le sol en x = -1 et x = 1 ; un câble est suspendu entre leurs sommets et s'abaisse au milieu, sans toucher le sol.
---
S1 = point(-1.4, 0, visible=faux)
S2 = point(1.4, 0, visible=faux)
segment(S1, S2, couleur="gris", epaisseur=2)
C0 = point(-1, 1.5431, visible=faux)
C1 = point(-0.9, 1.4331, visible=faux)
C2 = point(-0.8, 1.3374, visible=faux)
C3 = point(-0.7, 1.2552, visible=faux)
C4 = point(-0.6, 1.1855, visible=faux)
C5 = point(-0.5, 1.1276, visible=faux)
C6 = point(-0.4, 1.0811, visible=faux)
C7 = point(-0.3, 1.0453, visible=faux)
C8 = point(-0.2, 1.0201, visible=faux)
C9 = point(-0.1, 1.005, visible=faux)
C10 = point(0, 1, visible=faux)
C11 = point(0.1, 1.005, visible=faux)
C12 = point(0.2, 1.0201, visible=faux)
C13 = point(0.3, 1.0453, visible=faux)
C14 = point(0.4, 1.0811, visible=faux)
C15 = point(0.5, 1.1276, visible=faux)
C16 = point(0.6, 1.1855, visible=faux)
C17 = point(0.7, 1.2552, visible=faux)
C18 = point(0.8, 1.3374, visible=faux)
C19 = point(0.9, 1.4331, visible=faux)
C20 = point(1, 1.5431, visible=faux)
A = point(-1, 0, visible=faux)
B = point(1, 0, visible=faux)
segment(A, C0, couleur="noir", epaisseur=4)
segment(B, C20, couleur="noir", epaisseur=4)
segment(C0, C1, couleur="bleu", epaisseur=2)
segment(C1, C2, couleur="bleu", epaisseur=2)
segment(C2, C3, couleur="bleu", epaisseur=2)
segment(C3, C4, couleur="bleu", epaisseur=2)
segment(C4, C5, couleur="bleu", epaisseur=2)
segment(C5, C6, couleur="bleu", epaisseur=2)
segment(C6, C7, couleur="bleu", epaisseur=2)
segment(C7, C8, couleur="bleu", epaisseur=2)
segment(C8, C9, couleur="bleu", epaisseur=2)
segment(C9, C10, couleur="bleu", epaisseur=2)
segment(C10, C11, couleur="bleu", epaisseur=2)
segment(C11, C12, couleur="bleu", epaisseur=2)
segment(C12, C13, couleur="bleu", epaisseur=2)
segment(C13, C14, couleur="bleu", epaisseur=2)
segment(C14, C15, couleur="bleu", epaisseur=2)
segment(C15, C16, couleur="bleu", epaisseur=2)
segment(C16, C17, couleur="bleu", epaisseur=2)
segment(C17, C18, couleur="bleu", epaisseur=2)
segment(C18, C19, couleur="bleu", epaisseur=2)
segment(C19, C20, couleur="bleu", epaisseur=2)
texte(-1, -0.15, "-1")
texte(0, -0.15, "0")
texte(1, -0.15, "1")
```

On admet que, pour tout réel ~x~ de l'intervalle $[-1\,;1]$, la hauteur du câble est donnée par $f(x)=\dfrac{e^x+e^{-x}}{2}$.

1. Comparer ~f(-x)~ et ~f(x)~. Qu'en déduit-on pour la courbe ?
2. La forme du câble.
   a. Montrer que $f'(x)=\dfrac{e^x-e^{-x}}{2}$.
   b. Étudier le signe de ~f'(x)~, puis dresser le tableau de variations de ~f~ sur $[-1\,;1]$.
   c. À quelle hauteur, en mètres, se trouvent le point le plus bas du câble et ses points d'attache ? En déduire la **flèche** du câble, c'est-à-dire l'écart entre ces deux hauteurs. Arrondir au centimètre.
3. Le câble a-t-il la forme d'une parabole ?
   a. On pose $p(x)=1+ax^2$. Déterminer le réel ~a~ pour que la parabole d'équation $y=p(x)$ passe par les points d'attache. Vérifier qu'elle a le même sommet que le câble.
   b. Comparer ~f(0.5)~ et $p(0.5)$. Quel est l'écart, en centimètres ? Conclure.
4. Montrer que, pour tout réel ~x~ de $[-1\,;1]$, $(f(x))^2-(f'(x))^2=1$.
5. On admet que, pour tout réel ~x~ de $[0\,;1]$, la longueur du câble entre les points d'abscisses ~0~ et ~x~ est égale à ~f'(x)~, en unités du repère. Montrer que la longueur totale du câble est $e-\dfrac{1}{e}$ unités, puis la donner en mètres, au centimètre près.
6. Quelle est la pente de la tangente au câble au point d'attache ~x=1~ ? En déduire l'angle, au degré près, que fait cette tangente avec l'horizontale.
