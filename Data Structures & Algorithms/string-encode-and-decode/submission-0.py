class Solution:

    def encode(self, strs: List[str]) -> str:
        return "".join(f"{len(s)}#{s}" for s in strs)

    def decode(self, s: str) -> List[str]:
        print(s)
        result = []
        i = 0

        while i < len(s):
            j = i

            while s[j] != '#':
                j += 1

            num = int(s[i:j])

            h = j + 1

            val = s[h:h + num]
            result.append(val)

            i = h + num

        return result