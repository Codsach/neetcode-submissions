class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        groups = {}

        for word in strs:
            frequency = {}
            for char in word:
                if char in frequency:
                    frequency[char] +=1
                else:
                    frequency[char] = 1
            
            key = tuple(sorted(frequency.items()))

            if key in groups:
                groups[key].append(word)
            else:
                groups[key] = [word]
            
        return list(groups.values())

