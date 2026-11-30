class TrieNode:
    def __init__(self):
        self.children = {}
        self.word = False

class WordDictionary:
    def __init__(self):
        self.root = TrieNode()

    def addWord(self, word: str) -> None:
        node = self.root
        for c in word:
            if c not in node.children:
                node.children[c] = TrieNode()
            node = node.children[c]
        node.word = True

    def search(self, word: str) -> bool:
        def dfs(i: str, node: TrieNode) -> bool:
            if i >= len(word):
                return node.word

            if word[i] == '.':
                for c in node.children:
                    if dfs(i+1, node.children[c]):
                        return True
                return False

            if word[i] in node.children:
                return dfs(i+1, node.children[word[i]])
            
            return False
            
        return dfs(0, self.root)
