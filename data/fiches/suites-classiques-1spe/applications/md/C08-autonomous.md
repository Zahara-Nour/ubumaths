On part d'un triangle équilatéral coloré, de côté ~1~ et d'aire ~A~ : c'est l'étape ~0~. À chaque étape, on joint les milieux des côtés de chaque triangle coloré, ce qui le partage en quatre triangles équilatéraux identiques, puis on retire celui du milieu. La figure obtenue s'appelle le **triangle de Sierpiński**.

```figure
fenetre: -0.3 ; 10.9 ; -1.1 ; 2.8
taille: grande
description: Étapes 0, 1 et 2 du triangle de Sierpiński : un triangle coloré, puis ce triangle privé de son triangle central, puis la même opération dans chaque triangle restant.
---
P0 = point(0, 0, visible=faux)
P1 = point(3, 0, visible=faux)
P2 = point(1.5, 2.598, visible=faux)
polygone(P0, P1, P2, couleur="bleu", remplissage="bleu", opacite_fond=0.5)
texte(1.5, -0.6, "étape 0")
P3 = point(3.8, 0, visible=faux)
P4 = point(5.3, 0, visible=faux)
P5 = point(4.55, 1.299, visible=faux)
polygone(P3, P4, P5, couleur="bleu", remplissage="bleu", opacite_fond=0.5)
P6 = point(6.8, 0, visible=faux)
P7 = point(6.05, 1.299, visible=faux)
polygone(P4, P6, P7, couleur="bleu", remplissage="bleu", opacite_fond=0.5)
P8 = point(5.3, 2.598, visible=faux)
polygone(P5, P7, P8, couleur="bleu", remplissage="bleu", opacite_fond=0.5)
texte(5.3, -0.6, "étape 1")
P9 = point(7.6, 0, visible=faux)
P10 = point(8.35, 0, visible=faux)
P11 = point(7.975, 0.65, visible=faux)
polygone(P9, P10, P11, couleur="bleu", remplissage="bleu", opacite_fond=0.5)
P12 = point(9.1, 0, visible=faux)
P13 = point(8.725, 0.65, visible=faux)
polygone(P10, P12, P13, couleur="bleu", remplissage="bleu", opacite_fond=0.5)
P14 = point(8.35, 1.299, visible=faux)
polygone(P11, P13, P14, couleur="bleu", remplissage="bleu", opacite_fond=0.5)
P15 = point(9.85, 0, visible=faux)
P16 = point(9.475, 0.65, visible=faux)
polygone(P12, P15, P16, couleur="bleu", remplissage="bleu", opacite_fond=0.5)
P17 = point(10.6, 0, visible=faux)
P18 = point(10.225, 0.65, visible=faux)
polygone(P15, P17, P18, couleur="bleu", remplissage="bleu", opacite_fond=0.5)
P19 = point(9.85, 1.299, visible=faux)
polygone(P16, P18, P19, couleur="bleu", remplissage="bleu", opacite_fond=0.5)
P20 = point(9.1, 1.299, visible=faux)
P21 = point(8.725, 1.949, visible=faux)
polygone(P14, P20, P21, couleur="bleu", remplissage="bleu", opacite_fond=0.5)
P22 = point(9.475, 1.949, visible=faux)
polygone(P20, P19, P22, couleur="bleu", remplissage="bleu", opacite_fond=0.5)
P23 = point(9.1, 2.598, visible=faux)
polygone(P21, P22, P23, couleur="bleu", remplissage="bleu", opacite_fond=0.5)
texte(9.1, -0.6, "étape 2")
```

1. Exprimer en fonction de ~n~ l'aire totale colorée ~a_n~ à l'étape ~n~. À partir de quelle étape est-elle inférieure à ~1~ % de ~A~ ?
2. Exprimer en fonction de ~n~ la somme ~p_n~ des périmètres des triangles colorés à l'étape ~n~. Comparer l'évolution de ~a_n~ et celle de ~p_n~ lorsque ~n~ devient grand.
3. Combien de triangles a-t-on retirés en tout, de l'étape ~1~ à l'étape ~n~ ?
