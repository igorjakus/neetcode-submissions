class TrieNode:
    def __init__(self):
        self.children = [None] * 26
        self.end_of_word = False

class PrefixTree:
    def __init__(self):
        self.root = TrieNode()

    @staticmethod
    def _char_num(c: chr) -> int:
        return ord(c) - ord('a')

    def insert(self, word: str) -> None:
        current = self.root
        for c in word:
            i = self._char_num(c)

            if current.children[i] is None:
                current.children[i] = TrieNode()
    
            current = current.children[i]
        current.end_of_word = True

    def search(self, word: str) -> bool:
        current = self.root
        for c in word:
            i = self._char_num(c)

            if current.children[i] is None:
                return False

            current = current.children[i]
        return current.end_of_word

    def startsWith(self, prefix: str) -> bool:
        current = self.root
        for c in prefix:
            i = self._char_num(c)

            if current.children[i] is None:
                return False

            current = current.children[i]
        return True
        