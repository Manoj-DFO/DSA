from collections import deque

class Solution(object):
    def zigzagLevelOrder(self, root):

        if root is None:
            return []

        queue = deque([root])
        result = []
        left_to_right = True

        while queue:

            level = []

            for i in range(len(queue)):

                node = queue.popleft()

                if left_to_right:
                    level.append(node.val)

                else:
                    level.insert(0, node.val)

                if node.left:
                    queue.append(node.left)

                if node.right:
                    queue.append(node.right)

            result.append(level)

            left_to_right = not left_to_right

        return result