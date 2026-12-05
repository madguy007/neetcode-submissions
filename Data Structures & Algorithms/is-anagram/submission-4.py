class Solution:
    def isAnagram(self, s: str, t: str) -> bool:

        def count_values(word):
            w_dict = dict()
            sorted_word = sorted(word)
            for cha in sorted_word:
                if cha not in w_dict:
                    w_dict[cha] = 0
                w_dict[cha] += 1
            return w_dict

        s_dict = count_values(s)
        t_dict = count_values(t)

        if s_dict == t_dict:
            return True
        else:
            return False
        

        