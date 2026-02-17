"""
Reverse the order of words in a string (words stay intact; spaces between words).

APPROACH (one-liner, O(n) time and space):
- split() with no args splits on whitespace and strips leading/trailing spaces.
- [::-1] reverses the list of words.
- " ".join(...) puts them back with single spaces between words.
"""


def revers_words(s):
    # Split into words (whitespace-separated), reverse list, join with spaces
    return " ".join(s.split()[::-1])


# Example: " i love amgen " → "amgen love i"
print(revers_words(" i love amgen "))
