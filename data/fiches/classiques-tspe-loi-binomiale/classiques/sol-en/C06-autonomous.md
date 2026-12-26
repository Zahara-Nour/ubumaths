The receiver is wrong about a bit when more than half of the copies are flipped: we count the flipped copies with a binomial distribution.

1. Let ~X~ be the number of flipped copies among the ~3~ copies of a bit. We repeat the same trial, "send a copy of the bit", ~3~ times independently, with two outcomes: the copy is flipped (we call this a "success", with probability ~p~) or not. ~X~ counts the flipped copies, so ~X~ follows the distribution $\mathcal{B}(3\,;p)$. The receiver keeps a wrong value exactly when $X\geqslant 2$. Let ~f(p)~ be this probability:

   $$\begin{align*} f(p) &= P(X=2)+P(X=3) \\ &= 3p^2(1-p)+p^3 \\ &= 3p^2-2p^3 \end{align*}$$

   It is better to triple if ~f(p)<p~. We study the sign of the difference:

   $$\begin{align*} f(p)-p &= -p(2p^2-3p+1) \\ &= -p(1-p)(1-2p) \end{align*}$$

   Since ~0<p<1~, ~p(1-p)~ is strictly positive: the difference is strictly negative exactly when ~1-2p>0~.

   **A bit is wrong with probability ~3p^2-2p^3~, and it is better to triple if and only if $p<\dfrac{1}{2}$.**

2. **A single copy.** The message is intact if none of its $1\,000$ bits is flipped. The bits are independent:

   $$0.99^{1\,000}\approx 0.00004$$

   **Three copies.** Each bit is wrong with probability $f(0.01)=0.0003-0.000002=0.000298$. The bits of the message are independent, because their copies are all different:

   $$(1-0.000298)^{1\,000}\approx 0.7423$$

   **With ~r~ copies.** The number of flipped copies follows the distribution $\mathcal{B}(r\,;p)$, for the same reasons. The bit is wrong if at least $\dfrac{r+1}{2}$ copies are flipped. We try the odd integers one after the other:

   ```python
   from math import comb

   def wrong_bit(r, p):
       q = 1 - p
       s = 0
       for k in range((r + 1) // 2, r + 1):
           s = s + comb(r, k) * p**k * q**(r-k)
       return s

   def intact(r, p):
       return (1 - wrong_bit(r, p))**1000

   def copies(p, target):
       r = 1
       while intact(r, p) < target:
           r = r + 2
       return r

   print(copies(0.01, 0.999))
   print(intact(5, 0.01), intact(7, 0.01))
   ```

   The program first displays `7`, then the probabilities for ~5~ and ~7~ copies: about ~0.9902~ and ~0.9997~. **We need ~7~ copies of each bit**, that is, $7\,000$ bits sent.

3. Let ~Y~ be the number of flipped bits in a block of ~7~ bits. We repeat the same trial, "send a bit", ~7~ times independently, and ~Y~ counts the flipped bits: ~Y~ follows the distribution $\mathcal{B}(7\,;0.01)$. The block is right if $Y\leqslant 1$:

   $$\begin{align*} P(Y\leqslant 1) &= 0.99^7+7\times0.01\times0.99^6 \\ &\approx 0.99797 \end{align*}$$

   The message contains $\dfrac{1\,000}{4}=250$ independent blocks. We raise this probability, unrounded, to the power ~250~: we find about ~0.6015~. We send $250\times7=1\,750$ bits.

   | method | bits sent | intact message |
   | --- | --- | --- |
   | one copy | $1\,000$ | $0.00004$ |
   | Hamming | $1\,750$ | $0.6015$ |
   | $3$ copies | $3\,000$ | $0.7423$ |

   **Tripling is a little more reliable, but Hamming's code is far more economical**: it adds ~750~ bits to the message, instead of $2\,000$. Choosing the added bits well is more efficient than repeating everything.
