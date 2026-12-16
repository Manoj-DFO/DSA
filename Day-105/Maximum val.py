class Solution(object):
    def maxPathSum(self, root):

        maximum = [float('-inf')]
        def bts(root):

            if root is None:
                return 0

            left = max(0, bts(root.left))
            right = max(0, bts(root.right))

            maximum[0] = max(maximum[0], root.val+left+right)

            return root.val + max(right, left)

        bts(root)

        return maximum[0]