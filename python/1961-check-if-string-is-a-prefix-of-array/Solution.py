class Solution(object):
    def isPrefixString(self, s, words):
        ss=""
        for i in words:
            ss=ss+i
            if ss==s:
                return True
        return False
        