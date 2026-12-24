Start with an equilateral triangle of side ~1~: this is stage ~0~. At each stage, divide every side into three equal segments, draw an equilateral triangle pointing outwards on the middle segment, then erase that segment. The resulting figure is called the **Koch snowflake**.

```figure
fenetre: -0.3 ; 10.9 ; -1.9 ; 2.8
taille: grande
description: Stages 0, 1 and 2 of the Koch snowflake: an equilateral triangle, a six-pointed star, then the same star with a smaller triangle on each side.
---
P0 = point(0, 0, visible=faux)
P1 = point(3, 0, visible=faux)
P2 = point(1.5, 2.598, visible=faux)
polygone(P0, P1, P2, couleur="bleu", remplissage="bleu", opacite_fond=0.15)
texte(1.5, -1.4, "stage 0")
P3 = point(3.8, 0, visible=faux)
P4 = point(4.8, 0, visible=faux)
P5 = point(5.3, -0.866, visible=faux)
P6 = point(5.8, 0, visible=faux)
P7 = point(6.8, 0, visible=faux)
P8 = point(6.3, 0.866, visible=faux)
P9 = point(6.8, 1.732, visible=faux)
P10 = point(5.8, 1.732, visible=faux)
P11 = point(5.3, 2.598, visible=faux)
P12 = point(4.8, 1.732, visible=faux)
P13 = point(3.8, 1.732, visible=faux)
P14 = point(4.3, 0.866, visible=faux)
polygone(P3, P4, P5, P6, P7, P8, P9, P10, P11, P12, P13, P14, couleur="bleu", remplissage="bleu", opacite_fond=0.15)
texte(5.3, -1.4, "stage 1")
P15 = point(7.6, 0, visible=faux)
P16 = point(7.933, 0, visible=faux)
P17 = point(8.1, -0.289, visible=faux)
P18 = point(8.267, 0, visible=faux)
P19 = point(8.6, 0, visible=faux)
P20 = point(8.767, -0.289, visible=faux)
P21 = point(8.6, -0.577, visible=faux)
P22 = point(8.933, -0.577, visible=faux)
P23 = point(9.1, -0.866, visible=faux)
P24 = point(9.267, -0.577, visible=faux)
P25 = point(9.6, -0.577, visible=faux)
P26 = point(9.433, -0.289, visible=faux)
P27 = point(9.6, 0, visible=faux)
P28 = point(9.933, 0, visible=faux)
P29 = point(10.1, -0.289, visible=faux)
P30 = point(10.267, 0, visible=faux)
P31 = point(10.6, 0, visible=faux)
P32 = point(10.433, 0.289, visible=faux)
P33 = point(10.6, 0.577, visible=faux)
P34 = point(10.267, 0.577, visible=faux)
P35 = point(10.1, 0.866, visible=faux)
P36 = point(10.267, 1.155, visible=faux)
P37 = point(10.6, 1.155, visible=faux)
P38 = point(10.433, 1.443, visible=faux)
P39 = point(10.6, 1.732, visible=faux)
P40 = point(10.267, 1.732, visible=faux)
P41 = point(10.1, 2.021, visible=faux)
P42 = point(9.933, 1.732, visible=faux)
P43 = point(9.6, 1.732, visible=faux)
P44 = point(9.433, 2.021, visible=faux)
P45 = point(9.6, 2.309, visible=faux)
P46 = point(9.267, 2.309, visible=faux)
P47 = point(9.1, 2.598, visible=faux)
P48 = point(8.933, 2.309, visible=faux)
P49 = point(8.6, 2.309, visible=faux)
P50 = point(8.767, 2.021, visible=faux)
P51 = point(8.6, 1.732, visible=faux)
P52 = point(8.267, 1.732, visible=faux)
P53 = point(8.1, 2.021, visible=faux)
P54 = point(7.933, 1.732, visible=faux)
P55 = point(7.6, 1.732, visible=faux)
P56 = point(7.767, 1.443, visible=faux)
P57 = point(7.6, 1.155, visible=faux)
P58 = point(7.933, 1.155, visible=faux)
P59 = point(8.1, 0.866, visible=faux)
P60 = point(7.933, 0.577, visible=faux)
P61 = point(7.6, 0.577, visible=faux)
P62 = point(7.767, 0.289, visible=faux)
polygone(P15, P16, P17, P18, P19, P20, P21, P22, P23, P24, P25, P26, P27, P28, P29, P30, P31, P32, P33, P34, P35, P36, P37, P38, P39, P40, P41, P42, P43, P44, P45, P46, P47, P48, P49, P50, P51, P52, P53, P54, P55, P56, P57, P58, P59, P60, P61, P62, couleur="bleu", remplissage="bleu", opacite_fond=0.15)
texte(9.1, -1.4, "stage 2")
```

For every natural number ~n~, let ~c_n~ be the number of sides at stage ~n~, ~l_n~ the length of one side and ~p_n~ the perimeter.

1. The first stages.
   a. Write down ~c_0~, ~l_0~ and ~p_0~.
   b. By how many segments is each side replaced at the next stage? Deduce ~c_1~, ~l_1~ and ~p_1~.
2. The perimeter.
   a. Express ~c_{n+1}~ in terms of ~c_n~, then ~l_{n+1}~ in terms of ~l_n~. What type of sequence is each of these?
   b. Express ~c_n~ and ~l_n~ in terms of ~n~, then show that $p_n=3\times\left(\dfrac{4}{3}\right)^n$.
   c. Is the sequence ~(p_n)~ increasing or decreasing? Justify.
3. The function `seuil(S)` must return the smallest integer ~n~ such that ~p_n~ is strictly greater than `S`.

   ```python
   def seuil(S):
       n = 0
       p = 3
       while ......... :
           n = n + 1
           p = .........
       return n
   ```

   a. Fill in the dotted gaps.
   b. What do `seuil(100)` and `seuil(1000)` return? What can you conjecture about the perimeter as ~n~ becomes large?
4. The area. Let ~A~ be the area of the starting triangle and ~a_n~ the area of the figure at stage ~n~.
   a. Explain why each triangle added at stage ~n+1~ has area $\dfrac{A}{9^{n+1}}$.
   b. How many triangles are added at stage ~n+1~? Deduce that $a_{n+1}-a_n=\dfrac{A}{3}\times\left(\dfrac{4}{9}\right)^n$.
   c. By adding up the areas, show that:

      $$a_n=A\left(\dfrac{8}{5}-\dfrac{3}{5}\times\left(\dfrac{4}{9}\right)^n\right)$$

   d. Deduce that, for every natural number ~n~, $a_n<\dfrac{8}{5}A$.
5. What is surprising when you compare the results of questions 3) and 4)?
