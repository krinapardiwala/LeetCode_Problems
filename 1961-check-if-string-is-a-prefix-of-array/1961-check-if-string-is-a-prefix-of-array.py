class Solution(object):
    def isPrefixString(self, s, words):
        final_str=""
        for i in range(len(words)):
            final_str+=words[i]
            if s==final_str:
                return True
        return False