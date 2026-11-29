class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        store = {}
        for word in strs:
            if str(sorted(word)) in store:
                store[str(sorted(word))].append(word)
            else:
                store[str(sorted(word))] = [word]
        ans = []
        for key in store:
            ans.append(store[key])

        return ans
        