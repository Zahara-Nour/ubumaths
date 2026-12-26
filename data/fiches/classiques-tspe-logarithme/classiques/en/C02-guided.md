The sound of a string has a **frequency**, in hertz (Hz): the greater it is, the higher the note. Going up one **octave** means doubling the frequency. In **equal temperament**, the tuning used for pianos, the octave is divided into ~12~ **semitones**: going up one semitone always multiplies the frequency by the same number ~q>0~. For ~a>0~ and ~b~ real, we define $a^b=\mathrm{e}^{b\ln(a)}$; if ~b~ is an integer, this is the usual power.

1. The semitone.
   a. Explain why $q^{12}=2$. Deduce that $q=\mathrm{e}^{\frac{\ln(2)}{12}}=2^{\frac{1}{12}}$, then give an approximate value of ~q~ to the nearest $10^{-4}$.
   b. The reference note A has frequency ~440~ Hz. Let $f_n$ be the frequency of the note ~n~ semitones above it (~n~ an integer; below it if ~n<0~). Express $f_n$ in terms of ~n~.
   c. Calculate the frequencies of C (~n=3~), E (~n=7~) and the low A (~n=-12~), to the nearest hundredth.
2. Counting semitones. For ~n~ real, we say that two notes are ~n~ semitones apart when the ratio of their frequencies is $q^n$.
   a. Let ~r>0~. Show that $q^n=r$ if and only if $n=\dfrac{12\ln(r)}{\ln(2)}$.
   b. To the ear, two notes blend very well when the ratio of their frequencies is $\dfrac{3}{2}$ (the **perfect fifth**) or $\dfrac{5}{4}$ (the **major third**). How many semitones are there in these two intervals, to the nearest ~0.001~?
   c. On a piano, they are replaced with ~7~ and ~4~ semitones. Compare ~q^7~ with $\dfrac{3}{2}$ and ~q^4~ with $\dfrac{5}{4}$.
3. The circle of fifths. Going up by one perfect fifth after another, do we ever return to the starting note, give or take some octaves?
   a. Calculate the quotient $\dfrac{(3/2)^{12}}{2^7}$ as a fraction, then the difference in semitones between twelve perfect fifths and seven octaves.
   b. Suppose there are natural numbers ~a~ and ~b~, with $a\geqslant1$, such that $\left(\dfrac{3}{2}\right)^a=2^b$. Show that $3^a=2^{a+b}$, then find a contradiction. Conclude.
   c. The octave is divided into ~N~ equal steps, where ~N~ is an integer, $N\geqslant1$. Show that no whole number ~k~ of steps gives an exact fifth.
4. Why ~12~? The octave is still divided into ~N~ equal steps.
   a. Show that the perfect fifth is $N\times\dfrac{\ln(3/2)}{\ln(2)}$ steps.
   b. Let ~k~ be the integer nearest to this number. Show that the gap, in semitones, between ~k~ steps and the perfect fifth is $\delta_N=12\left|\dfrac{k}{N}-\dfrac{\ln(3/2)}{\ln(2)}\right|$. Calculate it, to the nearest ~0.001~, for ~N=5~, ~N=7~, ~N=12~ and ~N=19~.
   c. The following program must print the values of ~N~, from ~1~ to ~60~, that do better than all the previous ones. Complete it, run it, then comment.

      ```python
      from math import log

      quinte = log(3 / 2) / log(2)
      record = 12
      for N in range(1, 61):
          k = round(N * quinte)
          ecart = .........
          if .........:
              record = ecart
              print(N, k, round(ecart, 4))
      ```

5. The frets of a guitar. The frequency of the sound of a string is inversely proportional to the length that vibrates. The string is ~65~ cm long. When we press on fret number ~n~, at distance $d_n$ from the end of the neck (the nut), only the rest of the string vibrates, and the note goes up by ~n~ semitones.
   a. Show that $d_n=65\left(1-2^{-\frac{n}{12}}\right)$, in centimetres.
   b. Calculate $d_1$, $d_5$, $d_7$ and $d_{12}$, to the nearest hundredth. Where is the twelfth fret?
   c. Show that the gaps $d_{n+1}-d_n$ between neighbouring frets form a geometric sequence. What can be said about them?
