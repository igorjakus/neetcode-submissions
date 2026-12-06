class Solution:
    def isAlienSorted(self, words: List[str], order: str) -> bool:
        order_index = {c: i for i, c in enumerate(order)}

        for i in range(len(words) - 1):
            w1, w2 = words[i], words[i + 1]

            for c1, c2 in zip(w1, w2):
                if order_index[c1] < order_index[c2]:
                    break

                if order_index[c1] > order_index[c2]:
                    return False
            else:
                if len(w1) > len(w2):
                    return False

        return True