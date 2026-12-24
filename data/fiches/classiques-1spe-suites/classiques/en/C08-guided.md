Start with a shaded equilateral triangle of side ~1~ and area ~A~: this is stage ~0~. At each stage, join the midpoints of the sides of every shaded triangle, which divides it into four identical equilateral triangles, then remove the middle one. The resulting figure is called the **Sierpiński triangle**.

```figure
fenetre: -0.3 ; 10.9 ; -1.1 ; 2.8
taille: grande
description: Stages 0, 1 and 2 of the Sierpinski triangle: a shaded triangle, then the same triangle with its middle triangle removed, then the same operation in each remaining triangle.
---
P0 = point(0, 0, visible=faux)
P1 = point(3, 0, visible=faux)
P2 = point(1.5, 2.598, visible=faux)
polygone(P0, P1, P2, couleur="bleu", remplissage="bleu", opacite_fond=0.5)
texte(1.5, -0.6, "stage 0")
P3 = point(3.8, 0, visible=faux)
P4 = point(5.3, 0, visible=faux)
P5 = point(4.55, 1.299, visible=faux)
polygone(P3, P4, P5, couleur="bleu", remplissage="bleu", opacite_fond=0.5)
P6 = point(6.8, 0, visible=faux)
P7 = point(6.05, 1.299, visible=faux)
polygone(P4, P6, P7, couleur="bleu", remplissage="bleu", opacite_fond=0.5)
P8 = point(5.3, 2.598, visible=faux)
polygone(P5, P7, P8, couleur="bleu", remplissage="bleu", opacite_fond=0.5)
texte(5.3, -0.6, "stage 1")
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
texte(9.1, -0.6, "stage 2")
```

For every natural number ~n~, let ~t_n~ be the number of shaded triangles at stage ~n~ and ~c_n~ the side length of each of them.

1. Write down ~t_0~, ~t_1~, ~t_2~, then ~c_0~, ~c_1~, ~c_2~.
2. Justify that the sequences ~(t_n)~ and ~(c_n)~ are geometric, then express ~t_n~ and ~c_n~ in terms of ~n~.
3. The area. Let ~a_n~ be the total shaded area at stage ~n~.
   a. What fraction of the shaded area remains after each stage? Deduce that $a_n=A\times\left(\dfrac{3}{4}\right)^n$.
   b. Is the sequence ~(a_n)~ increasing or decreasing? Justify.
   c. Using a calculator, find the first stage at which the shaded area is less than $1\%$ of ~A~.
4. The perimeter. Let ~p_n~ be the sum of the perimeters of all the shaded triangles at stage ~n~.
   a. Show that $p_n=3\times\left(\dfrac{3}{2}\right)^n$.
   b. Is the sequence ~(p_n)~ increasing or decreasing? Work out ~p_{10}~ and ~p_{20}~, to the nearest whole number.
5. The removed triangles. Let ~r_n~ be the total number of triangles removed from stage ~1~ to stage ~n~, with ~n>=1~.
   a. How many triangles are removed at stage ~1~? At stage ~2~? At stage ~n~?
   b. Show that $r_n=\dfrac{3^n-1}{2}$.
6. What seems to happen to the shaded area and to the total perimeter when ~n~ becomes very large?
