class Solution(object):
    def findAnagrams(self, s, p):
        """
        :type s: str
        :type p: str
        :rtype: List[int]
        """
        result = []
        f1 = [0]*26
        f2 = [0]*26

        for c in p:
            f1[ord(c)-ord('a')] += 1

        for j in range(len(s)):
            f2[ord(s[j])-ord('a')] += 1

            if j >= len(p):
                f2[ord(s[j-len(p)] )-ord('a')] -= 1

            if j >= len(p)-1 and f1 == f2:
                result.append(j-len(p)+1)

        return(result)
