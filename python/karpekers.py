'''

read a number which is of 4 digit
arreange them in both accending and decending order
then subtract it 
the result should be 6714
otherwise repeat the iteration
until the number is 6714

'''


class Solution:
    def mergeAlternately(self, word1: str, word2: str) -> str:
        result = ""

        min_len = min(len(word1), len(word2))

        for i in range(min_len):
            result += word1[i]
            result += word2[i]

        result += word1[min_len:]
        result += word2[min_len:]

        return result