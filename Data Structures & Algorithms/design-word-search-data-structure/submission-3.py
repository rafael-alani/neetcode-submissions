class Node:
    def __init__(self):
        self.next: list["Node"] = [None] * 26
        self.end = False

class WordDictionary:

    def __init__(self):
        self.root = Node()

    def addWord(self, word: str) -> None:
        currNode = self.root

        for letter in word:
            idx = ord(letter) - ord('a')
            if currNode.next[idx] is None:
                currNode.next[idx] = Node()
            currNode = currNode.next[idx]
        
        currNode.end = True
    
    def search(self, word: str) -> bool:
        return self._search(self.root, word)

    def _search(self, currNode: Node, word: str) -> bool:

        for idx, letter in enumerate(word):
            id_node = ord(letter) - ord('a')
            if letter != '.':
                nextNode = currNode.next[id_node]
                if not nextNode:
                    return False
                currNode = nextNode

            else:
                for node in currNode.next:
                    if node is not None and self._search(node, word[idx + 1:]):
                        return True
                return False
            
        return currNode.end