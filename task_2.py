from trie import Trie
from typing import List

class LongestCommonWord(Trie):
    def find_longest_common_word(self, strings: List[str]) -> str:
        if not strings:
            return ""
        
        for word in strings:
            self.put(word, True)

        node = self.root
        lcp_chars = []
        while node.value is None and len(node.children) == 1:
            (ch, next_node), = node.children.items()
            lcp_chars.append(ch)
            node = next_node

        return "".join(lcp_chars)

def main() -> None:
	# Тести
    trie = LongestCommonWord()
    strings = ["flower", "flow", "flight"]
    assert trie.find_longest_common_word(strings) == "fl"

    trie = LongestCommonWord()
    strings = ["interspecies", "interstellar", "interstate"]
    assert trie.find_longest_common_word(strings) == "inters"

    trie = LongestCommonWord()
    strings = ["dog", "racecar", "car"]
    assert trie.find_longest_common_word(strings) == ""
    
if __name__ == "__main__":
    main()
    