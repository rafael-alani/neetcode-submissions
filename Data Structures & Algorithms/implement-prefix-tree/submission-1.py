class PrefixTree:
    class Node:
        def __init__(self, outer, end: bool = False):
            self.outer = outer
            self.end: bool = end
            self.next: dict[str, "PrefixTree.Node"] = {}

    def __init__(self):
        self.root = self.Node(self)

    def insert(self, word: str) -> None:
        currNode = self.root

        for letter in word:
            if letter not in currNode.next:
                currNode.next[letter] = self.Node(self)
            currNode = currNode.next[letter]
        
        currNode.end = True
    
    def _traverse(self, word: str) -> self.Node:
        currNode = self.root

        for letter in word:
            if letter not in currNode.next:
                return None
            else:
                currNode = currNode.next[letter]

        return currNode

    def search(self, word: str) -> bool:
        endNode = self._traverse(word)
        
        return endNode.end if endNode else False

    def startsWith(self, prefix: str) -> bool:
        
        return self._traverse(prefix) is not None