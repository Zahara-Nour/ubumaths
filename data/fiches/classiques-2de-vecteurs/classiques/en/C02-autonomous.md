Thales' theorem is about lengths. Vectors give a proof of it in a few lines, along with its converse.

$ABC$ is a triangle that is not flat. The point $M$ is on the line $(AB)$, the point $N$ is on the line $(AC)$, and both are different from $A$. Let ~x~ and ~y~ be the numbers such that $\overrightarrow{AM}=x\overrightarrow{AB}$ and $\overrightarrow{AN}=y\overrightarrow{AC}$.

```figure
fenetre: -1 ; 10 ; -1 ; 7
taille: moyenne
description: A triangle ABC, in blue. M is on the segment AB and N is on the segment AC. The segment MN is orange.
---
polygone(point(3, 6, visible=faux), point(0, 0, visible=faux), point(9, 0, visible=faux), couleur="bleu", epaisseur=2, opacite_fond=0)
segment(point(1, 2, visible=faux), point(7, 2, visible=faux), couleur="orange", epaisseur=2)
A = point(3, 6, couleur="noir", etiquette="haut")
B = point(0, 0, couleur="noir", etiquette="bas-gauche")
C = point(9, 0, couleur="noir", etiquette="bas-droite")
M = point(1, 2, couleur="orange", etiquette="gauche")
N = point(7, 2, couleur="orange", etiquette="haut-droite")
```

**A tool.** If two vectors $\vec{u}$ and $\vec{v}$ are not collinear and if $p\,\vec{u}=q\,\vec{v}$, then ~p=0~ and ~q=0~.

For example, if $(a-3)\,\vec{u}=(b+1)\,\vec{v}$, then ~a-3=0~ and ~b+1=0~, so ~a=3~ and ~b=-1~.

1. Prove the tool. It may help to suppose that ~p~ is not zero and to express $\vec{u}$ in terms of $\vec{v}$.
2. The theorem and its converse.
   a. Suppose that $(MN)$ is parallel to $(BC)$. So there is a number ~k~ such that $\overrightarrow{MN}=k\overrightarrow{BC}$. Prove that ~x=y=k~. Deduce that, for the lengths, $\dfrac{AM}{AB}=\dfrac{AN}{AC}=\dfrac{MN}{BC}$.
   b. Suppose now that ~x=y~. Prove that $(MN)$ is parallel to $(BC)$.
3. We only know that, for the lengths, $AM=\dfrac{1}{2}AB$ and $AN=\dfrac{1}{2}AC$. Are the lines $(MN)$ and $(BC)$ necessarily parallel? Study all the possible cases for ~x~ and ~y~.
4. A segment $[AB]$ is drawn. We want to place a point $R$ such that $\overrightarrow{AR}=\dfrac{1}{5}\overrightarrow{AB}$, without measuring anything. Suggest a construction with a pair of compasses, an unmarked ruler and a set square. Justify it.
