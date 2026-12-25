Thales' theorem is about lengths. Vectors give a proof of it in a few lines, along with its converse. They also help to avoid a trap.

Throughout the exercise, $ABC$ is a triangle that is not flat. The point $M$ is on the line $(AB)$, the point $N$ is on the line $(AC)$, and both are different from $A$.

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

1. An example. In the figure, $\overrightarrow{AM}=\dfrac{2}{3}\overrightarrow{AB}$ and $\overrightarrow{AN}=\dfrac{2}{3}\overrightarrow{AC}$.
   a. Write $\overrightarrow{MN}=\overrightarrow{MA}+\overrightarrow{AN}$. Deduce that $\overrightarrow{MN}=\dfrac{2}{3}\overrightarrow{BC}$.
   b. What can be deduced about the lines $(MN)$ and $(BC)$? For the lengths, give the value of the ratios $\dfrac{AM}{AB}$, $\dfrac{AN}{AC}$ and $\dfrac{MN}{BC}$.
2. A tool. Let $\vec{u}$ and $\vec{v}$ be two vectors that are **not collinear**, and ~p~ and ~q~ two numbers such that $p\,\vec{u}=q\,\vec{v}$. We want to show that ~p=0~ and ~q=0~.
   a. Suppose that ~p~ is not zero. Express $\vec{u}$ in terms of $\vec{v}$. Why is this impossible?
   b. So ~p=0~. Deduce that ~q=0~.
   c. An example: find the numbers ~a~ and ~b~ such that $(a-3)\,\vec{u}=(b+1)\,\vec{v}$.
3. The theorem. Let ~x~ and ~y~ be the numbers such that $\overrightarrow{AM}=x\overrightarrow{AB}$ and $\overrightarrow{AN}=y\overrightarrow{AC}$. Suppose that $(MN)$ is parallel to $(BC)$.
   a. Why is there a number ~k~ such that $\overrightarrow{MN}=k\overrightarrow{BC}$? Going through $A$, show that $y\overrightarrow{AC}-x\overrightarrow{AB}=k\overrightarrow{AC}-k\overrightarrow{AB}$.
   b. Deduce that $(y-k)\overrightarrow{AC}=(x-k)\overrightarrow{AB}$, then that ~x=y=k~.
   c. Deduce that, for the lengths, $\dfrac{AM}{AB}=\dfrac{AN}{AC}=\dfrac{MN}{BC}$.
4. The converse. Suppose now that ~x=y~.
   a. Show that $\overrightarrow{MN}=x\overrightarrow{BC}$. Conclude.
   b. Draw a figure with $x=y=-\dfrac{1}{2}$. Where is the point $A$ in relation to $M$ and $B$? How does the sign of ~x~ reveal this situation?
5. The trap. Take $x=\dfrac{1}{2}$ and $y=-\dfrac{1}{2}$.
   a. Check that, for the lengths, $\dfrac{AM}{AB}=\dfrac{AN}{AC}$. Draw a figure. Do the lines $(MN)$ and $(BC)$ seem to be parallel?
   b. Suppose that $\overrightarrow{MN}=k\overrightarrow{BC}$. Show that:

      $$\left(-\dfrac{1}{2}-k\right)\overrightarrow{AC}=\left(\dfrac{1}{2}-k\right)\overrightarrow{AB}$$

      Conclude.
   c. In lower secondary school, the converse also requires the points to be "in the same order". What does this condition become for ~x~ and ~y~?
6. An application: dividing a segment $[AB]$ into three equal parts, without measuring it.
   a. Draw a segment $[AB]$, then a ray starting at $A$ that does not pass through $B$. With a pair of compasses, mark $E$, $F$ and $G$ on it such that $\overrightarrow{AE}=\overrightarrow{EF}=\overrightarrow{FG}$. Draw $(GB)$. The parallel to $(GB)$ through $E$ meets $[AB]$ at $R$. The one through $F$ meets $[AB]$ at $T$.
   b. Show that $\overrightarrow{AR}=\dfrac{1}{3}\overrightarrow{AB}$ and $\overrightarrow{AT}=\dfrac{2}{3}\overrightarrow{AB}$. Conclude.
