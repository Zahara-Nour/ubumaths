Une courroie tendue entoure deux poulies de centres ~O~ et $O'$, de rayons ~25~ cm et ~5~ cm, avec $OO'=40$ cm. Le brin du haut touche les poulies en ~T~ et $T'$. La droite $(TT')$ est tangente aux deux cercles, donc perpendiculaire aux rayons $[OT]$ et $[O'T']$. On note ~H~ le projeté orthogonal de $O'$ sur ~(OT)~. La figure est symétrique par rapport à la droite $(OO')$.

```figure
fenetre: -2.8 ; 5.2 ; -2.7 ; 2.8
taille: moyenne
description: Deux poulies, une grande de centre O et une petite de centre O′, reliées par une courroie tendue. Le brin du haut touche la grande poulie en T et la petite en T′. H est sur le rayon [OT], et (O′H) est perpendiculaire à (OT).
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
H = point(1, 1.732, etiquette="gauche")
segment(H, O2, couleur="bleu", trait="tirets")
angle(O, H, O2, marque="carre", couleur="bleu", arcRadiusPx=12)
```

1. Le brin du haut.
   a. Montrer que $HTT'O'$ est un rectangle. En déduire que ~OH=20~ cm.
   b. Calculer $\cos\widehat{HOO'}$. En déduire la mesure en radians de l'angle $\widehat{HOO'}$.
   c. Calculer la valeur exacte de $TT'$.
2. La longueur de la courroie.
   a. Sur la grande poulie, la courroie suit un arc de cercle. Quel est son angle au centre, en radians ? Calculer la longueur de cet arc.
   b. Justifier que les droites ~(OT)~ et $(O'T')$ sont parallèles. En déduire l'angle au centre, puis la longueur de l'arc suivi par la courroie sur la petite poulie.
   c. Calculer la longueur totale de la courroie : valeur exacte, puis arrondi au millimètre.
3. La courroie ne glisse pas. La grande poulie fait un tour par seconde.
   a. De quelle longueur un point de la courroie avance-t-il en une seconde ?
   b. Combien de tours par seconde la petite poulie fait-elle ? Donner sa vitesse de rotation en radians par seconde.
4. On écarte les poulies : $OO'=60$ cm. On croise aussi la courroie : les poulies tournent alors en sens contraires. La parallèle à $(TT')$ passant par $O'$ coupe la droite ~(OT)~ en ~K~.

   ```figure
   fenetre: -2.8 ; 7.2 ; -2.7 ; 3.2
   taille: grande
   description: Les mêmes poulies, plus éloignées, avec une courroie croisée : le brin qui part de T, en haut de la grande poulie, arrive en T′, en bas de la petite, après avoir traversé (OO′). La parallèle à (TT′) passant par O′ coupe la droite (OT) en K, à l'extérieur de la poulie.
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
   K = point(1.5, 2.598, etiquette="haut")
   segment(T, K, couleur="bleu", trait="tirets")
   segment(K, O2, couleur="bleu", trait="tirets")
   ```

   a. Montrer que ~OK=30~ cm, puis que $\widehat{KOO'}=\dfrac{\pi}{3}$.
   b. Calculer la valeur exacte de $TT'$.
   c. Montrer que la courroie suit, sur chaque poulie, un arc d'angle au centre $\dfrac{4\pi}{3}$. En déduire la longueur totale de la courroie.
5. On remplace les poulies par deux poulies de rayons ~20~ cm et ~10~ cm, toujours avec $OO'=60$ cm. Faut-il changer la courroie croisée ?
