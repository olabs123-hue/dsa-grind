# ======================================
# LeetCode Problem: text justification
# Language: python3
# Link: https://leetcode.com/problems/text-justification/
# Synced by: LinkCode
# Date: 12/1/2026, 3:32:05 AM
# ======================================



class Solution:
    def fullJustify(self, words: List[str], maxWidth: int) -> List[str]:
        result = []
        i = 0

        while i < len(words):
            j = i
            line_length = 0

            # Find words that fit in the current line
            while j < len(words) and line_length + len(words[j]) + (j - i) <= maxWidth:
                line_length += len(words[j])
                j += 1

            spaces = maxWidth - line_length
            gaps = j - i - 1

            # Last line or line with only one word
            if j == len(words) or gaps == 0:
                line = " ".join(words[i:j])
                line += " " * (maxWidth - len(line))

            else:
                space_per_gap = spaces // gaps
                extra_spaces = spaces % gaps

                line = ""

                for k in range(i, j - 1):
                    line += words[k]
                    line += " " * (
                        space_per_gap + (1 if k - i < extra_spaces else 0)
                    )

                line += words[j - 1]

            result.append(line)
            i = j

        return result
