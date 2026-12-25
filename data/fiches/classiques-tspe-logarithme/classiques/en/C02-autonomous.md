Going up one **octave** means doubling the frequency of a note. In **equal temperament**, the tuning used for pianos, the octave is divided into ~12~ **semitones**: going up one semitone always multiplies the frequency by the same number ~q>0~. To the ear, two notes blend very well when the ratio of their frequencies is $\dfrac{3}{2}$: this is the **perfect fifth**.

For ~a>0~ and ~b~ real, we define $a^b=\mathrm{e}^{b\ln(a)}$; if ~b~ is an integer, this is the usual power. For ~n~ real, we say that two notes are ~n~ semitones apart when the ratio of their frequencies is $q^n$.

1. Find ~q~. Show that two notes whose frequencies are in the ratio ~r>0~ are $\dfrac{12\ln(r)}{\ln(2)}$ semitones apart. How many semitones are there in a perfect fifth, to the nearest ~0.001~?
2. A tuner goes up by one perfect fifth after another. What is the difference, in semitones, between twelve perfect fifths and seven octaves? Prove that no number of perfect fifths (at least one) gives a whole number of octaves.
3. The octave is now divided into ~N~ equal steps, where ~N~ is an integer, $N\geqslant1$. The perfect fifth is replaced with the whole number ~k~ of steps that is nearest to it.
   a. Show that the gap between the two, in semitones, is $12\left|\dfrac{k}{N}-\dfrac{\ln(3/2)}{\ln(2)}\right|$. Can it be zero?
   b. Write a Python program that prints the values of ~N~, from ~1~ to ~60~, that do better than all the previous ones. Why was ~12~ chosen?
