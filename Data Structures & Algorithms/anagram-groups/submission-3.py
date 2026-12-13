class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        # time complexity: O(m*n)
        #space complexity: O(m)
        hash_map=defaultdict(list)
        for word in strs:         
            key_list=[0]*26
            for character in word:
                key_list[ord(character)-ord('a')]+=1
            hash_map[tuple(key_list)].append(word)
        return list(hash_map.values())
        


        # strs = ["act","pots","tops","cat","stop","hat"]
        # hash_map=[]
        # word="act"
        # key_list=[index]
        # hash_map[index].append(word)
        # 
