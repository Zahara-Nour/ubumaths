Going up by an interval means multiplying the frequency. The logarithm turns these multiplications into additions: it makes it possible to count semitones.

1.
   a. Twelve semitones make one octave: multiplying ~12~ times in a row by ~q~ is the same as multiplying by ~2~. So **$q^{12}=2$**. Since ~q>0~, we take the logarithm: $12\ln(q)=\ln(2)$, so $\ln(q)=\dfrac{\ln(2)}{12}$. Thus **$q=\mathrm{e}^{\frac{\ln(2)}{12}}$**, and this is $2^{\frac{1}{12}}$ by definition. The calculator gives **$q\approx1.0595$**.
   b. Going up one semitone multiplies the frequency by ~q~: the sequence ~(f_n)~ is geometric with common ratio ~q~ and first term $f_0=440$. Going down one semitone divides by ~q~: the same formula holds for ~n<0~. **For every integer ~n~, $f_n=440\times q^n$.**
   c. $f_3=440\times2^{\frac{3}{12}}\approx523.25$ and $f_7=440\times2^{\frac{7}{12}}\approx659.26$. Finally, $f_{-12}=\dfrac{440}{q^{12}}=\dfrac{440}{2}=220$. **C is at about ~523.25~ Hz, E at about ~659.26~ Hz and the low A at ~220~ Hz.**

2.
   a. We have $q^n=\mathrm{e}^{n\ln(q)}$, so $\ln(q^n)=\dfrac{n\ln(2)}{12}$. Two strictly positive real numbers are equal if and only if their logarithms are equal:

      $$\begin{align*} q^n=r &\iff \dfrac{n\ln(2)}{12}=\ln(r) \\ &\iff n=\dfrac{12\ln(r)}{\ln(2)} \end{align*}$$

   b. For the fifth, $\dfrac{12\ln(3/2)}{\ln(2)}\approx7.020$. For the third, $\dfrac{12\ln(5/4)}{\ln(2)}\approx3.863$. **The perfect fifth is about ~7.020~ semitones and the major third about ~3.863~ semitones.**
   c. $q^7\approx1.4983$, instead of ~1.5~: **the fifth on a piano is almost exact**, very slightly too low. $q^4\approx1.2599$, instead of ~1.25~: **the third on a piano is clearly too high**, by almost ~0.14~ of a semitone.

3.
   a. We calculate:

      $$\dfrac{(3/2)^{12}}{2^7}=\dfrac{3^{12}}{2^{19}}=\dfrac{531\,441}{524\,288}\approx1.0136$$

      The difference, in semitones, is:

      $$\dfrac{12}{\ln(2)}\ln\left(\dfrac{531\,441}{524\,288}\right)\approx0.235$$

      **After twelve perfect fifths, we end up almost a quarter of a semitone too high.**
   b. We multiply both sides by ~2^a~: $3^a=2^b\times2^a=2^{a+b}$. Now ~3^a~ is a product of odd numbers, so it is odd. Since $a+b\geqslant1$, $2^{a+b}$ is even. A number cannot be both even and odd: **this is impossible**.

      So going up by ~a~ perfect fifths never gives a whole number ~b~ of octaves. **The circle of perfect fifths never closes.**
   c. One step multiplies the frequency by $2^{\frac{1}{N}}$. If ~k~ steps gave an exact fifth, we would have $2^{\frac{k}{N}}=\dfrac{3}{2}$, with ~k>0~ since $\dfrac{3}{2}>1$. We raise to the power ~N~: $2^k=\left(\dfrac{3}{2}\right)^N$. From the previous question, with ~a=N~ and ~b=k~, this is impossible. **No scale with equal steps contains an exact fifth.**

4.
   a. Let ~x~ be the number of steps. We look for ~x~ such that $2^{\frac{x}{N}}=\dfrac{3}{2}$, that is $\dfrac{x}{N}\ln(2)=\ln\left(\dfrac{3}{2}\right)$. So **$x=N\times\dfrac{\ln(3/2)}{\ln(2)}$**.
   b. The gap is $|k-x|$ steps. The octave contains ~N~ steps and ~12~ semitones: one step is $\dfrac{12}{N}$ semitones. So:

      $$\delta_N=\dfrac{12}{N}|k-x|=12\left|\dfrac{k}{N}-\dfrac{x}{N}\right|$$

      Since $\dfrac{x}{N}=\dfrac{\ln(3/2)}{\ln(2)}$, **this is the required formula**. This number is about ~0.58496~.

      | $N$ | $5$ | $7$ | $12$ | $19$ |
      | --- | --- | --- | --- | --- |
      | $k$ | $3$ | $4$ | $7$ | $11$ |
      | $\delta_N$ | $0.180$ | $0.162$ | $0.020$ | $0.072$ |

   c. We write the gap from the previous question, then compare it with the best gap found so far:

      ```python
      from math import log

      quinte = log(3 / 2) / log(2)
      record = 12
      for N in range(1, 61):
          k = round(N * quinte)
          ecart = 12 * abs(k / N - quinte)
          if ecart < record:
              record = ecart
              print(N, k, round(ecart, 4))
      ```

      The program prints:

      | $N$ | $k$ | gap |
      | --- | --- | --- |
      | $1$ | $1$ | $4.9804$ |
      | $2$ | $1$ | $1.0196$ |
      | $3$ | $2$ | $0.9804$ |
      | $5$ | $3$ | $0.1804$ |
      | $7$ | $4$ | $0.1624$ |
      | $12$ | $7$ | $0.0196$ |
      | $29$ | $17$ | $0.0149$ |
      | $41$ | $24$ | $0.0048$ |
      | $53$ | $31$ | $0.0007$ |

      With ~12~ steps, the gap is eight times smaller than with ~7~. To do better, we need at least ~29~ steps, and the gain is small. **The number ~12~ is an excellent compromise**: an almost exact fifth, with few keys.

5.
   a. When we press on fret ~n~, the length that vibrates is $65-d_n$. The frequency is inversely proportional to this length: multiplying the frequency by ~q^n~ means dividing the length by ~q^n~. So:

      $$65-d_n=\dfrac{65}{q^n}=65\times2^{-\frac{n}{12}}$$

      Thus **$d_n=65\left(1-2^{-\frac{n}{12}}\right)$**.
   b. $d_1\approx3.65$, $d_5\approx16.31$, $d_7\approx21.62$ and $d_{12}=65\left(1-\dfrac{1}{2}\right)=32.5$, in centimetres. **The twelfth fret is in the middle of the string**: half the string gives the octave.

      ```figure
      fenetre: -0.8 ; 13.6 ; -1.2 ; 2.5
      taille: grande
      description: A horizontal string 65 cm long, from the nut on the left to the bridge on the right. Frets 1 to 12 get closer and closer together; fret 12 is in the middle of the string.
      ---
      segment(point(0, 0, visible=faux), point(0, 1.2, visible=faux), couleur="noir", epaisseur=4)
      segment(point(13, 0.2, visible=faux), point(13, 1, visible=faux), couleur="noir", epaisseur=4)
      segment(point(0, 0, visible=faux), point(6.5, 0, visible=faux), couleur="gris")
      segment(point(0, 1.2, visible=faux), point(6.5, 1.2, visible=faux), couleur="gris")
      segment(point(0, 0.6, visible=faux), point(13, 0.6, visible=faux), couleur="bleu", epaisseur=2)
      segment(point(0.73, 0, visible=faux), point(0.73, 1.2, visible=faux), couleur="orange")
      texte(0.73, -0.4, "1", couleur="orange")
      segment(point(1.418, 0, visible=faux), point(1.418, 1.2, visible=faux), couleur="orange")
      segment(point(2.068, 0, visible=faux), point(2.068, 1.2, visible=faux), couleur="orange")
      texte(2.068, -0.4, "3", couleur="orange")
      segment(point(2.682, 0, visible=faux), point(2.682, 1.2, visible=faux), couleur="orange")
      segment(point(3.261, 0, visible=faux), point(3.261, 1.2, visible=faux), couleur="orange")
      texte(3.261, -0.4, "5", couleur="orange")
      segment(point(3.808, 0, visible=faux), point(3.808, 1.2, visible=faux), couleur="orange")
      segment(point(4.324, 0, visible=faux), point(4.324, 1.2, visible=faux), couleur="orange")
      texte(4.324, -0.4, "7", couleur="orange")
      segment(point(4.811, 0, visible=faux), point(4.811, 1.2, visible=faux), couleur="orange")
      segment(point(5.27, 0, visible=faux), point(5.27, 1.2, visible=faux), couleur="orange")
      texte(5.27, -0.4, "9", couleur="orange")
      segment(point(5.704, 0, visible=faux), point(5.704, 1.2, visible=faux), couleur="orange")
      segment(point(6.113, 0, visible=faux), point(6.113, 1.2, visible=faux), couleur="orange")
      segment(point(6.5, 0, visible=faux), point(6.5, 1.2, visible=faux), couleur="orange", epaisseur=3)
      texte(6.5, -0.4, "12", couleur="orange")
      texte(0.1, 1.6, "nut", couleur="noir")
      texte(12.5, 1.6, "bridge", couleur="noir")
      ```

   c. We calculate:

      $$\begin{align*} d_{n+1}-d_n &= 65\left(2^{-\frac{n}{12}}-2^{-\frac{n+1}{12}}\right) \\ &= 65\left(1-2^{-\frac{1}{12}}\right)\times2^{-\frac{n}{12}} \end{align*}$$

      Now $2^{-\frac{n}{12}}=\left(2^{-\frac{1}{12}}\right)^n$. **The gaps form a geometric sequence with common ratio $2^{-\frac{1}{12}}\approx0.944$ and first term $d_1\approx3.65$.** The common ratio is between ~0~ and ~1~ and the first term is positive: the frets get closer and closer together.
