from trie import Trie, TrieNode

class Homework(Trie):
    def count_words_with_suffix(self, pattern: str) -> int:
        if not isinstance(pattern, str):
            raise TypeError("pattern must be a string")
        if pattern == "":
            return self.size

        # Лінива ітерація по всіх словах без створення великого списку
        def _iter(node: TrieNode, path: list[str]):
            if node.value is not None:
                yield "".join(path)
            for ch, nxt in node.children.items():
                path.append(ch)
                yield from _iter(nxt, path)
                path.pop()

        cnt = 0
        for word in _iter(self.root, []):
            if word.endswith(pattern):
                cnt += 1
        return cnt

    def has_prefix(self, prefix: str) -> bool:
        if not isinstance(prefix, str):
            raise TypeError("prefix must be a string")
        if prefix == "":
            return not self.is_empty()

        node = self.root
        for ch in prefix:
            node = node.children.get(ch)
            if node is None:
                return False

        if node.value is not None:
            return True

        # ранній вихід без формування списків
        stack = list(node.children.values())
        while stack:
            cur = stack.pop()
            if cur.value is not None:
                return True
            stack.extend(cur.children.values())
        return False

def main() -> None:
    trie = Homework()
    words = ["apple", "application", "banana", "cat"]
    for i, word in enumerate(words):
        trie.put(word, i)

    # Перевірка кількості слів, що закінчуються на заданий суфікс
    assert trie.count_words_with_suffix("e") == 1  # apple
    assert trie.count_words_with_suffix("ion") == 1  # application
    assert trie.count_words_with_suffix("a") == 1  # banana
    assert trie.count_words_with_suffix("at") == 1  # cat

    # Перевірка наявності префікса
    assert trie.has_prefix("app") is True  # apple, application
    assert trie.has_prefix("bat") is False
    assert trie.has_prefix("ban") is True  # banana
    assert trie.has_prefix("ca") is True  # cat

if __name__ == "__main__":
    main()
