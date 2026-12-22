# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:


        deepest_diameter = 0


        def max_node_height(node):
            nonlocal deepest_diameter

            if not node:
                return 0

            left_h = max_node_height(node.left)
            right_h = max_node_height(node.right)

            deepest_diameter = max(deepest_diameter, left_h + right_h)

            return max(left_h, right_h) + 1



        max_node_height(root)

        return deepest_diameter
        