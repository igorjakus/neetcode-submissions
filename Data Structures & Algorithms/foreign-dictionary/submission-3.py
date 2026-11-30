from collections import defaultdict


class Solution:
    def foreignDictionary(self, words: List[str]) -> str:
        # build dag
        chars = set(c for w in words for c in w)
        adj = defaultdict(set)
        for i in range(len(words) - 1):
            w1, w2 = words[i], words[i + 1]
            min_len = min(len(w1), len(w2))
            diff_found = False

            for j in range(min_len):
                if w1[j] != w2[j]:
                    adj[w1[j]].add(w2[j])
                    diff_found = True
                    break
            
            if (not diff_found) and (len(w1) > len(w2)):
                return ""

        visited = set()
        visiting = set()
        res = []

        def dfs(c):
            if c in visiting:
                return True # cycle

            if c in visited:
                return False # already processed this part of DAG

            visiting.add(c)
            for v in adj[c]:
                if dfs(v):
                    return True
            
            visiting.remove(c)
            visited.add(c)
            res.append(c)

        for c in chars:
            if c not in visited:
                if dfs(c):
                    return ""

        return "".join(reversed(res))
        