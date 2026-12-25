Une plaque de bois a la forme d'un triangle $ABC$, avec ~BC=12~ dm. Sa hauteur $[AH]$ mesure ~8~ dm. Le point $H$ est sur $[BC]$, avec ~BH=5~ dm.

On découpe dans la plaque un rectangle $MNPQ$ : $Q$ et $P$ sont sur $[BC]$, $M$ est sur $[AB]$ et $N$ est sur $[AC]$. On note ~x~ la hauteur $MQ$ du rectangle, en dm, et ~f(x)~ son aire, en dm².

```figure
fenetre: -1 ; 13 ; -2.2 ; 9
taille: moyenne
description: Un triangle ABC de base BC = 12 dm. Sa hauteur AH, en tirets, mesure 8 dm. Le point H est sur BC, plus près de B que de C. Un rectangle MNPQ, en orange, est posé sur BC : Q et P sur BC, M sur AB, N sur AC. Sa hauteur MQ est marquée x.
---
polygone(point(1.625, 2.6, visible=faux), point(9.725, 2.6, visible=faux), point(9.725, 0, visible=faux), point(1.625, 0, visible=faux), couleur="orange", remplissage="orange", opacite_fond=0.25, epaisseur=2)
polygone(point(5, 8, visible=faux), point(0, 0, visible=faux), point(12, 0, visible=faux), couleur="bleu", remplissage="bleu", opacite_fond=0.08, epaisseur=2)
segment(point(5, 8, visible=faux), point(5, 0, visible=faux), couleur="gris", epaisseur=2, trait="tirets")
angle(point(5, 8, visible=faux), point(5, 0, visible=faux), point(12, 0, visible=faux), marque="carre", couleur="gris")
A = point(5, 8, etiquette="haut")
B = point(0, 0, etiquette="bas-gauche")
C = point(12, 0, etiquette="bas-droite")
H = point(5, 0, etiquette="bas")
M = point(1.625, 2.6, etiquette="haut-gauche")
N = point(9.725, 2.6, etiquette="haut-droite")
P = point(9.725, 0, etiquette="bas")
Q = point(1.625, 0, etiquette="bas")
texte(2.05, 1.3, "x")
texte(5.3, 5.2, "8 dm", ancre="gauche")
vecteur(point(6, -1.25, visible=faux), point(0, -1.25, visible=faux), couleur="gris")
vecteur(point(6, -1.25, visible=faux), point(12, -1.25, visible=faux), couleur="gris")
texte(6, -1.75, "12 dm")
```

1. Exprimer ~f(x)~ en fonction de ~x~ et préciser les valeurs que ~x~ peut prendre. Avec un tableau de valeurs et une courbe, conjecturer les variations de ~f~ et son maximum.
2. Démontrer cette conjecture : pour deux nombres ~a~ et ~b~ avec ~a<b~, on pourra factoriser ~f(b)-f(a)~. Donner les dimensions du plus grand rectangle. Quelles hauteurs ~x~ donnent une aire d'au moins ~18~ dm² ?
3. Un triangle quelconque. On note maintenant ~BC=L~ et ~AH=h~, avec $H$ sur $[BC]$, extrémités comprises. On note ~S~ l'aire du triangle.
   a. Quelle fraction de ~S~ le plus grand rectangle occupe-t-il ? Énoncer le résultat, puis le démontrer. On pourra calculer la différence entre l'aire maximale attendue et ~f(x)~, puis y reconnaître un carré.
   b. Une autre plaque est un triangle rectangle de côtés ~6~, ~8~ et ~10~ dm. Vaut-il mieux poser le rectangle sur l'hypoténuse ou sur le côté de ~8~ dm ?
4. La preuve par pliage. On dessine la première plaque sur du papier, avec le rectangle de hauteur ~x=4~. On plie les trois coins vers l'intérieur : $AMN$ le long de $[MN]$, $BMQ$ le long de $[MQ]$ et $CNP$ le long de $[NP]$. Où arrivent les points $A$, $B$ et $C$ ? Expliquer pourquoi ce pliage donne, sans calcul d'aire, la fraction trouvée à la question 3) a).
