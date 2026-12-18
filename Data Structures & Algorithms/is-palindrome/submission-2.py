class Solution:
    def isPalindrome(self, s: str) -> bool:
        singleString = "".join(ch for ch in s if ch.isalnum())
        print(singleString)
        if len(singleString) == 0:
            return True
        i = 0
        j = len(singleString) - 1
        while singleString[i].lower() == singleString[j].lower():
            i += 1
            j -= 1
            if i >= j:
                return True

        return False