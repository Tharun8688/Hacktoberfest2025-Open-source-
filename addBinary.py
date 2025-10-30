class Solution(object):
    def addBinary(self, a, b):
        """
        :type a: str
        :type b: str
        :rtype: str
        """
        i, j = len(a) - 1, len(b) - 1
        carry = 0
        result = []

        while i >= 0 or j >= 0 or carry:
            total = carry
            if i >= 0:
                total += int(a[i])
                i -= 1
            if j >= 0:
                total += int(b[j])
                j -= 1

            result.append(str(total % 2))  # current bit
            carry = total // 2             # carry for next iteration

        # reverse result since we built it backwards
        return ''.join(reversed(result))

# Example usage
a = "11"
b = "1"
obj = Solution()
print(obj.addBinary(a, b))  # Output: "100"
