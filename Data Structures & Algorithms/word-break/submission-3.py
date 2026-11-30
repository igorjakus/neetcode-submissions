from functools import cache

class TrieNode:
    def __init__(self):
        self.children = {}
        self.word = False

class Trie:
    def __init__(self, words=None):
        self.root = TrieNode()

        if words is not None:
            for word in words:
                self.add(word)
    
    def add(self, word: str) -> None:
        node = self.root
        for c in word:
            if c not in node.children:
                node.children[c] = TrieNode()
            node = node.children[c]
        node.word = True

    def search(self, word: str) -> bool:
        node = self.root
        for c in word:
            if c not in node.children:
                return False
            node = node.children[c]
        return node.word

    def __contains__(self, word: str):
        return self.search(word)


class Solution:    
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        trie = Trie(wordDict)

        @cache
        def rec(s: str):            
            if s in trie:
                return True
            
            for i in range(len(s)):
                left_s = s[:i]
                right_s = s[i:]
                if rec(left_s) and rec(right_s):
                    return True

            return False

        return rec(s)
