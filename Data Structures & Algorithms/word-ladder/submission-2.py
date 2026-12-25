from collections import deque, defaultdict

class Solution:
    def ladderLength(self, beginWord: str, endWord: str, wordList: List[str]) -> int:
        if endWord not in wordList:
            return 0

        neighbors = defaultdict(list)
        wordList.append(beginWord)

        # For each word generate its wildcard patterns
        for word in wordList:
            for i in range(len(word)):
                pattern = word[:i] + "*" + word[i + 1:]
                neighbors[pattern].append(word)

        visit = set([beginWord])
        q = deque([beginWord])
        level = 0
        while q:
            level += 1

            # Finish the whole level before moving to the next one
            for _ in range(len(q)):
                word = q.popleft()
                if word == endWord:
                    return level

                # Computer the word's wildcard patterns
                for i in range(len(word)):
                    pattern = word[:i] + "*" + word[i + 1:]

                    # For each neighbor sharing the same wildcard pattern mark it as visited and add it to the queue
                    for neighbor in neighbors[pattern]:
                        if neighbor not in visit:
                            visit.add(neighbor)
                            q.append(neighbor)

        return 0