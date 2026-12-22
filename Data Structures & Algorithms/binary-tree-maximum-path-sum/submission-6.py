# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxPathSum(self, root: Optional[TreeNode]) -> int:
        max_path_sum = -math.inf

        def get_tree_max_path_sum(node):
            nonlocal max_path_sum

            if not node:
                return 0

            left_sum = max(0, get_tree_max_path_sum(node.left))
            right_sum = max(0, get_tree_max_path_sum(node.right))
            local_max_path_sum = node.val + left_sum + right_sum
            max_path_sum = max(max_path_sum, local_max_path_sum)

            return node.val + max(left_sum, right_sum)

        get_tree_max_path_sum(root)

        return max_path_sum
        