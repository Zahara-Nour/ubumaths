Ada and Basile arrange to meet between 12:00 and 13:00, without agreeing on a time. Each of them arrives at a random time, waits for the other for ~15~ minutes, then leaves. What is the probability that they meet?

Let ~X~ be Ada's arrival time and ~Y~ be Basile's, in minutes after midday. We assume that ~X~ and ~Y~ are independent and follow the uniform distribution on $[0\,;60]$.

1. Two examples.
   a. Ada arrives at 12:20. Between which times must Basile arrive to meet her? What is the probability of this event?
   b. Same question if Ada arrives at 12:05.
2. We represent the two arrivals by the point $M(X\,;Y)$. It is a random point in a square of side ~60~.

   ```figure
   fenetre: -9 ; 68 ; -11 ; 68
   taille: moyenne
   description: An empty square of side 60, with a grid every 5 units. On the horizontal axis, Ada's arrival, X, from 0 to 60; on the vertical axis, Basile's arrival, Y, from 0 to 60.
   ---
   pour i de 1 a 11:
       segment(point(5*i, 0, visible=faux), point(5*i, 60, visible=faux), couleur="gris", epaisseur=0.5)
       segment(point(0, 5*i, visible=faux), point(60, 5*i, visible=faux), couleur="gris", epaisseur=0.5)
   polygone(point(0, 0, visible=faux), point(60, 0, visible=faux), point(60, 60, visible=faux), point(0, 60, visible=faux), couleur="noir", epaisseur=2)
   texte(0, -3.5, "0", couleur="noir")
   texte(15, -3.5, "15", couleur="noir")
   texte(30, -3.5, "30", couleur="noir")
   texte(45, -3.5, "45", couleur="noir")
   texte(60, -3.5, "60", couleur="noir")
   texte(-4, 15, "15", couleur="noir")
   texte(-4, 30, "30", couleur="noir")
   texte(-4, 45, "45", couleur="noir")
   texte(-4, 60, "60", couleur="noir")
   texte(30, -8.5, "X: Ada's arrival", couleur="noir")
   texte(17, 64.5, "Y: Basile's arrival", couleur="noir")
   ```

   a. Show that Ada and Basile meet if and only if $X-15\leqslant Y\leqslant X+15$.
   b. Copy the square. Colour the region where the point ~M~ must be for them to meet.
3. We assume that the probability that ~M~ falls in a region of the square is equal to the area of this region divided by the area of the square.
   a. Calculate the total area of the region that is not coloured.
   b. Deduce the probability that the two friends meet. Is it more or less than one chance in two?
4. They decide to wait for each other for ~a~ minutes instead of ~15~, where ~a~ is a number in $[0\,;60]$.
   a. Show that the probability of meeting is $p(a)=1-\left(1-\dfrac{a}{60}\right)^2$.
   b. For how many minutes must they wait to have one chance in two of meeting? And for a ~90~% chance? Round to one decimal place.
5. Let ~D~ be the time between the two arrivals, in minutes: it is the difference between ~X~ and ~Y~, taken as positive.
   a. Explain why $P(D\leqslant t)=p(t)$ for all ~t~ in $[0\,;60]$. Deduce that ~D~ has density $f(t)=\dfrac{1}{30}\left(1-\dfrac{t}{60}\right)$ on $[0\,;60]$.
   b. Calculate the expected value of ~D~ and interpret it.
6. We go back to a wait of ~15~ minutes. We want to find the probability of meeting again with an integral. Let $g(x)$ be the probability that Basile meets Ada when she arrives ~x~ minutes after midday.
   a. Express $g(x)$ in terms of ~x~ on $[0\,;15]$, on $[15\,;45]$, then on $[45\,;60]$.
   b. We assume that the probability of meeting is the mean value of ~g~ on $[0\,;60]$. Find the result of question 3) b) again.
