class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s1) > len(s2):
            return False
        count1 = {}
        count2 = {}
        for i in range(len(s1)):
            count1[s1[i]] = 1 + count1.get(s1[i],0) #{a:1,b:1,c:1}
        l = 0
        r = len(s1) - 1
        for i in range(len(s1)):
            count2[s2[i]] = 1 + count2.get(s2[i],0)
        while (r < len(s2)):
            if count2 == count1:
                return True
            count2[s2[l]]-=1
            if (count2[s2[l]]==0):
                del count2[s2[l]]
            l+=1
            r+=1
            if r < len(s2):
                count2[s2[r]] = 1 + count2.get(s2[r],0)
        return False

            
            
            
        