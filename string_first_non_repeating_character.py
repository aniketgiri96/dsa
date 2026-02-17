"""
Find the first character in a string that appears exactly once (first non-repeating).

APPROACH (two passes, O(n) time, O(1) or O(k) space for k unique chars):
- Pass 1: Count frequency of every character (e.g. with Counter).
- Pass 2: Scan string in order; return the first character with count == 1.
- Order of iteration in the string gives "first"; count gives "non-repeating".
"""


from collections import Counter


def first_unique_char(s):
    # Pass 1: build frequency map for each character
    freq = Counter(s)

    # Pass 2: first character with frequency 1 is the answer
    for ch in s:
        if freq[ch] == 1:
            return ch
    # No unique character
    return None


# Example: "aabbeeccdff" → 'd' is first with count 1
print(first_unique_char("aabbeeccdff"))
