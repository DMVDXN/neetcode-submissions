class Solution:
    def isValid(self, s: str) -> bool:
        seen = []
        #create a scanner that scans throughout the string
        #when it comes across a bracket store its seen appearnce once and iterate each time
        for char in s:

            if char in"([{":
                seen.append(char)

            else:
                if not seen:
                    return False
                opening= seen[-1]


        
                if(opening == "(" and char ==")" or (opening =="[" and char=="]") or (opening== "{" and char =="}")):
                    seen.pop()
                else:
                    return False

        return len(seen)==0
