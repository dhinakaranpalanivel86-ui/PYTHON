class Solution(object):
    def wordPattern(self, pattern, s):
        word = s.split()
        if len(pattern) != len(word):
            return False
        charword = {}
        wordchar = {}
        for ch,word in zip(pattern, word):
            if ch in charword:
                if charword[ch] != word:
                    return False
            else:
                if word in wordchar and wordchar[word] != ch:
                    return False
                charword[ch] = word
                wordchar[word] = ch
        return True 
        