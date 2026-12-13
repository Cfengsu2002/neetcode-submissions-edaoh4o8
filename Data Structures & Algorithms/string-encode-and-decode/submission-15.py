class Solution:
    def encode(self, strs: List[str]) -> str:
        #
        #
        #
        new_dictionary=[]
        for word in strs:
            new_dictionary.append(str(len(word)))
            new_dictionary.append("#")
            new_dictionary.append(word)
        return "".join(new_dictionary)
    def decode(self, s: str) -> List[str]:
        # 5#hello13#worldworldtwo
        i=0
        answer=[]
        while i<len(s):
            num=""
            while s[i]!='#':
                num+=s[i]
                i=i+1
            num=int(num)
            i+=1 #11
            j=i+num #24
            answer.append(s[i:j])
            i=j
        return answer#[hello, ]