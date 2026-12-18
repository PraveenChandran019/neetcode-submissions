class Solution:
    def isPalindrome(self, s: str) -> bool:
        str2 = str1.replace(' ','').lower()

        start = 0
        end = len(str2)-1
        while start < end:
            if str2[start] != str2[end]:
                return False
            else:
                start += 1
                end -= 1
        return True
