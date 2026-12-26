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

Pour tout entier naturel ~n~, on note ~t_n~ le nombre de triangles colorés à l'étape ~n~ et ~c_n~ la longueur du côté de chacun d'eux.

1. Donner ~t_0~, ~t_1~, ~t_2~, puis ~c_0~, ~c_1~, ~c_2~.
2. Justifier que les suites ~(t_n)~ et ~(c_n)~ sont géométriques, puis exprimer ~t_n~ et ~c_n~ en fonction de ~n~.
3. L'aire. On note ~a_n~ l'aire totale colorée à l'étape ~n~.
   a. Quelle fraction de l'aire colorée reste-t-il après chaque étape ? En déduire que $a_n=A\times\left(\dfrac{3}{4}\right)^n$.
   b. Déterminer le sens de variation de la suite ~(a_n)~.
   c. À l'aide de la calculatrice, déterminer la première étape où l'aire colorée est inférieure à ~1~ % de ~A~.
4. Le périmètre. On note ~p_n~ la somme des périmètres de tous les triangles colorés à l'étape ~n~.
   a. Montrer que $p_n=3\times\left(\dfrac{3}{2}\right)^n$.
   b. Déterminer le sens de variation de la suite ~(p_n)~. Calculer ~p_{10}~ et ~p_{20}~, à l'unité près.
5. Les triangles retirés. On note ~r_n~ le nombre total de triangles retirés de l'étape ~1~ à l'étape ~n~, avec ~n>=1~.
   a. Combien de triangles retire-t-on à l'étape ~1~ ? à l'étape ~2~ ? à l'étape ~n~ ?
   b. Montrer que $r_n=\dfrac{3^n-1}{2}$.
6. Que semblent devenir l'aire colorée et le périmètre total lorsque ~n~ devient très grand ?
