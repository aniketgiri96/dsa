def revers_words(s):
    return " ".join(s.split()[:: -1])
    
print(revers_words(" i love amgen "))