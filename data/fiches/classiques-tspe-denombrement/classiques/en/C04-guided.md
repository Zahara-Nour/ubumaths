An **anagram** of a word is a word formed with the same letters, each used the same number of times, in any order. Here, the word obtained may have no meaning, and the original word counts as one of its own anagrams: TASHM and MATHS are two anagrams of MATHS.

1. Letters that are all different.
   a. How many anagrams does the word MATHS have?
   b. We put all these anagrams in alphabetical order, as in a dictionary. How many start with A or with H? What is the position of the word MATHS?
2. Repeated letters. ANAGRAMME, the French word for "anagram", has ~9~ letters: three As, two Ms, one N, one G, one R and one E.
   a. First method. We paint the three As and the two Ms in colours that are all different: the ~9~ letters are then distinct. How many words can be formed with these painted letters? How many painted words give the same anagram when the colours are removed? Deduce the number of anagrams.
   b. Second method. We first choose the places of the three As among the ~9~ places, then those of the two Ms, then we place the other letters. Find the result again.
3. With constraints. How many anagrams of ANAGRAMME:
   a. start and end with A?
   b. have their three As side by side?
   c. have their two Ms side by side?
4. Never two As next to each other.
   a. We first write the ~6~ other letters. In how many ways can this be done?
   b. These ~6~ letters leave ~7~ slots: before the first one, between two letters, after the last one. Deduce the number of anagrams of ANAGRAMME in which two As are never next to each other.
   c. We choose an anagram of ANAGRAMME at random, all being equally likely. What is the probability that no two As in it are next to each other?
5. The general case. A word of ~n~ letters contains a first letter ~a~ times, a second one ~b~ times, a third one ~c~ times, and so on.
   a. Show that the number of its anagrams is $\dfrac{n!}{a!\times b!\times c!\times\ldots}$. How many anagrams does the word MISSISSIPPI have?
   b. A word of ~n~ letters is made up of ~k~ letters D and ~n-k~ letters H. What is the number of its anagrams? Explain it directly, with combinations.
6. Check with Python. The instruction `permutations(mot)` goes through all the ways of arranging the letters of the word, as if they were all distinct. The instruction `set` keeps only one copy of each result.

   ```python
   from itertools import permutations

   mots = set(permutations("ANAGRAMME"))
   print(len(mots))
   ```

   a. How many arrangements does this program go through? What does it print?
   b. Why is it better not to try it as it is with MISSISSIPPI?
