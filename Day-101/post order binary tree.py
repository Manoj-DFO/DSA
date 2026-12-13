class Solution(object):
    def postorderTraversal(self, root):

        result = []

        def postorder2(node):

            if node is None:
                return None

            postorder2(node.left)
            postorder2(node.right)
            result.append(node.val)
            

        postorder2(root)
        
        return result