class Solution(object):
    def simplifyPath(self, path):
        stack = []

        parts = path.split('/')

        for p in parts:
            if p == '' or p == '.':
                continue
            elif p == '..':
                if stack:
                    stack.pop()
            else:
                stack.append(p)

        return '/' + '/'.join(stack)


path = "/home/user/Documents/../Pictures"
obj = Solution()
print(obj.simplifyPath(path))