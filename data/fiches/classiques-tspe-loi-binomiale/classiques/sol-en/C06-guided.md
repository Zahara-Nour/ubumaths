The receiver is wrong about a bit when more than half of the copies are flipped: we count the flipped copies with a binomial distribution.

1.
   a. We repeat the same trial, "send a copy of the bit", ~3~ times independently. Each trial has two outcomes: the copy is flipped (we call this a "success", with probability ~p~) or not. ~X~ counts the flipped copies, so **~X~ follows the distribution $\mathcal{B}(3\,;p)$**.
   b. The receiver keeps a wrong value exactly when at least ~2~ copies out of ~3~ are flipped:

      $$\begin{align*} f(p) &= P(X=2)+P(X=3) \\ &= 3p^2(1-p)+p^3 \\ &= 3p^2-2p^3 \end{align*}$$

   c. We calculate $f(0.1)=3\times0.01-2\times0.001=0.028$. **With ~3~ copies, a bit is wrong in ~2.8~% of cases, instead of ~10~%.** In exchange, we send three times as many bits.

2.
   a. We take out the factor ~-p~, then we expand the other product:

      $$\begin{align*} f(p)-p &= -2p^3+3p^2-p \\ &= -p(2p^2-3p+1) \end{align*}$$

      Now $(1-p)(1-2p)=1-3p+2p^2$. **So $f(p)-p=-p(1-p)(1-2p)$.**
   b. It is better to triple if ~f(p)<p~. Since ~0<p<1~, ~p(1-p)~ is strictly positive: ~f(p)-p~ is strictly negative exactly when ~1-2p>0~. **Tripling is useful if and only if $p<\dfrac{1}{2}$.** If $p=\dfrac{1}{2}$, it changes nothing; if $p>\dfrac{1}{2}$, it is worse.
   c. The two copies are different if only one of them is flipped, the first or the second. The probability is $p(1-p)+(1-p)p=2p(1-p)$. The receiver then sees that there is an error, but **it does not know which of the two copies is the right one**: it cannot correct the error.

      Both copies are flipped with probability ~p^2~. They are then equal: **the receiver notices nothing** and keeps a wrong value.

      With ~2~ copies, we can detect an error, but never correct it. At least ~3~ copies are needed.

3.
   a. The message is intact if none of the $1\,000$ bits is flipped. The bits are independent, and each one is right with probability ~0.99~:

      $$0.99^{1\,000}\approx 0.00004$$

      **The message almost never arrives intact.**
   b. Each bit is wrong with probability:

      $$f(0.01)=3\times0.0001-2\times0.000001=0.000298$$

      The bits of the message are independent, because their copies are all different. The probability that the $1\,000$ bits are right is:

      $$(1-0.000298)^{1\,000}\approx 0.7423$$

      **When each bit is tripled, the message is intact almost three times out of four.**

4. For an odd integer ~r~, the number of flipped copies among the ~r~ copies of a bit follows the distribution $\mathcal{B}(r\,;p)$, for the same reasons as in question 1) a). The bit is wrong if at least $\dfrac{r+1}{2}$ copies are flipped. We calculate this probability, then the probability of an intact message, and we try ~r=1~, ~r=3~, ~r=5~, and so on:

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
   for r in [1, 3, 5, 7]:
       print(r, wrong_bit(r, 0.01))
       print(intact(r, 0.01))
   ```

   The program first displays `7`, then values that we round:

   | $r$ | wrong bit | intact message |
   | --- | --- | --- |
   | $1$ | $0.01$ | $0.00004$ |
   | $3$ | $0.000298$ | $0.7423$ |
   | $5$ | $9.85\times10^{-6}$ | $0.9902$ |
   | $7$ | $3.42\times10^{-7}$ | $0.9997$ |

   **We need ~7~ copies of each bit, so we send $7\,000$ bits.**

5.
   a. Let ~Y~ be the number of flipped bits in a block of ~7~ bits. We repeat the same trial, "send a bit", ~7~ times independently, and ~Y~ counts the flipped bits: ~Y~ follows the distribution $\mathcal{B}(7\,;0.01)$. The block is right if $Y\leqslant 1$:

      $$\begin{align*} P(Y\leqslant 1) &= 0.99^7+7\times0.01\times0.99^6 \\ &\approx 0.99797 \end{align*}$$

      **A block is right with a probability of about ~0.99797~.**
   b. The message contains $\dfrac{1\,000}{4}=250$ blocks, and the blocks are independent. We raise the previous probability, unrounded, to the power ~250~: we find about ~0.6015~. **The message is intact with a probability of about ~0.6015~, and we send $250\times7=1\,750$ bits.**
   c. We gather the results, from the least expensive to the most expensive:

      | method | bits sent | intact message |
      | --- | --- | --- |
      | one copy | $1\,000$ | $0.00004$ |
      | Hamming | $1\,750$ | $0.6015$ |
      | $3$ copies | $3\,000$ | $0.7423$ |
      | $5$ copies | $5\,000$ | $0.9902$ |
      | $7$ copies | $7\,000$ | $0.9997$ |

      **The more reliable we want the message to be, the more bits we have to send.** But Hamming's code is very economical: with only ~750~ bits more than the message, it raises the probability from almost ~0~ to about ~0.6~. Tripling does a little better, but requires $2\,000$ bits more than the message. Choosing the added bits well is more efficient than repeating everything.
