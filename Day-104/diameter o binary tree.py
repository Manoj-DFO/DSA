class Solution(object):
    def diameterOfBinaryTree(self, root):

        diameter = [0]

        def height(root):

            if root is None:
                return 0

            left = height(root.left)
            right = height(root.right)

            diameter[0] = max(diameter[0], left + right)

            return max(left, right) + 1

        height(root)

        return diameter[0]