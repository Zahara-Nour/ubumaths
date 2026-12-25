Une courroie tendue entoure deux poulies de centres ~O~ et $O'$, de rayons ~25~ cm et ~5~ cm, avec $OO'=40$ cm. Le brin du haut touche les poulies en ~T~ et $T'$. La droite $(TT')$ est tangente aux deux cercles, donc perpendiculaire aux rayons $[OT]$ et $[O'T']$. La figure est symétrique par rapport à la droite $(OO')$.

```figure
fenetre: -2.8 ; 5.2 ; -2.7 ; 2.8
taille: moyenne
description: Deux poulies, une grande de centre O et une petite de centre O′, reliées par une courroie tendue. Le brin du haut touche la grande poulie en T et la petite en T′.
---
O = point(0, 0, etiquette="gauche")
O2 = point(4, 0, etiquette="aucune")
T = point(1.25, 2.165, etiquette="haut")
T2 = point(4.25, 0.433, etiquette="aucune")
U = point(1.25, -2.165, visible=faux)
U2 = point(4.25, -0.433, visible=faux)
cercle(O, 2.5, couleur="gris", remplissage="gris", opacite_fond=0.15)
cercle(O2, 0.5, couleur="gris", remplissage="gris", opacite_fond=0.15)
segment(T, T2, couleur="orange", epaisseur=3)
segment(U, U2, couleur="orange", epaisseur=3)
arc(O, rayon=2.5, debut=60, fin=300, couleur="orange", epaisseur=3)
arc(O2, rayon=0.5, debut=-60, fin=60, couleur="orange", epaisseur=3)
segment(O, O2, couleur="noir")
segment(O, T, couleur="noir")
segment(O2, T2, couleur="noir")
angle(O, T, T2, marque="carre", couleur="noir", arcRadiusPx=12)
texte(4.84, 0, "O′")
texte(4.5, 0.7, "T′")
```

1. Déterminer la longueur de la courroie : valeur exacte, puis arrondi au millimètre. On pourra utiliser le projeté orthogonal ~H~ de $O'$ sur ~(OT)~.
2. La courroie ne glisse pas et la grande poulie fait un tour par seconde. Quelle est la vitesse de rotation de la petite poulie, en tours par seconde, puis en radians par seconde ?
3. On écarte les poulies : $OO'=60$ cm. On croise aussi la courroie : les poulies tournent alors en sens contraires. Déterminer la nouvelle longueur de la courroie. On pourra utiliser la parallèle à $(TT')$ passant par $O'$.

   ```figure
   fenetre: -2.8 ; 7.2 ; -2.7 ; 3.2
   taille: grande
   description: Les mêmes poulies, plus éloignées, avec une courroie croisée : le brin qui part de T, en haut de la grande poulie, arrive en T′, en bas de la petite, après avoir traversé (OO′).
   ---
   O = point(0, 0, etiquette="gauche")
   O2 = point(6, 0, etiquette="aucune")
   T = point(1.25, 2.165, etiquette="aucune")
   texte(0.75, 1.92, "T")
   T2 = point(5.75, -0.433, etiquette="aucune")
   U = point(1.25, -2.165, visible=faux)
   U2 = point(5.75, 0.433, visible=faux)
   cercle(O, 2.5, couleur="gris", remplissage="gris", opacite_fond=0.15)
   cercle(O2, 0.5, couleur="gris", remplissage="gris", opacite_fond=0.15)
   segment(T, T2, couleur="orange", epaisseur=3)
   segment(U, U2, couleur="orange", epaisseur=3)
   arc(O, rayon=2.5, debut=60, fin=300, couleur="orange", epaisseur=3)
   arc(O2, rayon=0.5, debut=-120, fin=120, couleur="orange", epaisseur=3)
   segment(O, O2, couleur="noir")
   segment(O, T, couleur="noir")
   segment(O2, T2, couleur="noir")
   texte(6.84, 0, "O′")
   texte(5.55, -0.74, "T′")
   ```

4. On remplace les poulies par deux poulies de rayons ~20~ cm et ~10~ cm, toujours avec $OO'=60$ cm. Faut-il changer la courroie croisée ?
