class Solution(object):
    def reverseString(self, s):
       n = len(s)
       copy = s[:]
       for i in range(n):
          s[i] = copy[n - 1 - i]