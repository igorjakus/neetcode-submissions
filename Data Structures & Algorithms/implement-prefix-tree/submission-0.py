class TrieNode:
    def __init__(self, val: chr, end: bool = False):
        self.val = val
        self.end = end
        self.children = {}

class PrefixTree:
    def __init__(self):
        self.root = TrieNode(val=None)

    def insert(self, word: str) -> None:
        current = self.root
        for c in word:
            if c not in current.children:
                current.children[c] = TrieNode(c)            
            current = current.children[c]
        current.end = True

    def search(self, word: str) -> bool:
        current = self.root
        for c in word:
            if c not in current.children:
                return False
            current = current.children[c]
        return current.end

    def startsWith(self, prefix: str) -> bool:
        current = self.root
        for c in prefix:
            if c not in current.children:
                return False
            current = current.children[c]
        return True
        