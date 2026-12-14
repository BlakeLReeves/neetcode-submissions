class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        seen = {} 

        for s in strs:
                freq = [0] * 26

                for char in s:
                    freq[ord(char) - ord('a')] += 1
                    
                seen.setdefault(tuple(freq), []).append(s)

        return list(seen.values())