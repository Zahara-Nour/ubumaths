Un jardinier veut tracer un massif ovale. Il plante deux piquets $F(4\,;0)$ et $F'(-4\,;0)$, et noue à chacun une extrémité d'une corde de longueur ~10~ (repère orthonormé, unité : ~1~ m). Puis il déplace un crayon $M$ en gardant toujours la corde tendue : $MF+MF'=10$. Quelle courbe obtient-il ?

```figure
fenetre: -6.2 ; 6.2 ; -1.2 ; 3.4
axes: oui
graduations: non
description: Deux piquets F et F′ sur l'axe des abscisses, en 4 et en −4. Le crayon M tend la corde : elle forme les segments [F′M] et [MF].
---
F = point(4, 0, etiquette="bas")
F' = point(-4, 0, etiquette="bas")
M = point(3, 2.4, couleur="bleu", etiquette="haut-droite")
O = point(0, 0, etiquette="bas-gauche")
segment(F', M, couleur="orange")
segment(M, F, couleur="orange")
texte(-1.2, 1.65, "corde", couleur="orange")
```

**Un objet nouveau : l'ellipse**

Soit $F$ et $F'$ deux points distincts et ~a~ un réel tel que $2a>FF'$. L'**ellipse** de **foyers** $F$ et $F'$ associée à ~a~ est l'ensemble des points $M$ du plan tels que $MF+MF'=2a$.

**Exemple.** Ici $FF'=8$ et ~2a=10~, donc ~a=5~. Pour $M(4\,;1.8)$, on calcule $MF=1.8$ et $MF'=\sqrt{8^2+1.8^2}=\sqrt{67.24}=8.2$. La somme vaut ~10~ : $M$ est sur l'ellipse. Pour $N(4\,;2)$, $NF=2$ et $NF'=\sqrt{68}\approx8.25$ : la somme n'est pas égale à ~10~, $N$ n'est pas sur l'ellipse.

1. Démontrer que l'ellipse du jardinier est exactement l'ensemble des points $M(x\,;y)$ tels que $\dfrac{x^2}{25}+\dfrac{y^2}{9}=1$. On pourra calculer $MF'^2-MF^2$, factoriser, en déduire $MF$ et $MF'$ en fonction de ~x~, puis écrire $MF^2$ de deux façons. Ne pas oublier la réciproque.
2. Soit ~a~ et ~c~ deux réels tels que ~0<c<a~, et l'ellipse des points $M$ tels que $MF+MF'=2a$, avec $F(c\,;0)$ et $F'(-c\,;0)$. On pose $b=\sqrt{a^2-c^2}$. Démontrer que cette ellipse a pour équation $\dfrac{x^2}{a^2}+\dfrac{y^2}{b^2}=1$. Le jardinier veut un massif de ~4~ m de long sur ~2.4~ m de large : où planter les piquets, et avec quelle longueur de corde ?
3. Soit $\mathcal{C}$ le cercle de centre $O$ et de rayon ~5~. À chaque point $P(x\,;y)$, on associe le point $Q\left(x\,;\dfrac{3y}{5}\right)$. Démontrer que $P$ est sur $\mathcal{C}$ si et seulement si $Q$ est sur l'ellipse du jardinier. En découpant le disque en bandes verticales très fines, presque rectangulaires, expliquer comment l'aire du disque donne celle de l'intérieur de l'ellipse (on admet que ce procédé est exact), puis calculer cette aire, en m², au dixième près.
4. L'orbite de la comète de Halley est à peu près une ellipse dont le Soleil occupe un foyer, avec $a\approx17.8$ et $c\approx17.2$. L'unité est l'unité astronomique (ua), la distance moyenne de la Terre au Soleil. Calculer la plus petite et la plus grande distance de la comète au Soleil.

   Source : NASA, Jet Propulsion Laboratory, Small-Body Database ; valeurs arrondies.
