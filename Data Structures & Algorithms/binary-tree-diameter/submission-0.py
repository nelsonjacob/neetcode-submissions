# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:


        deepestDiameter = 0



        def recurse(root):
            nonlocal deepestDiameter

            if not root:
                return 0

            left_height = recurse(root.left)
            right_height = recurse(root.right) 

            deepestDiameter = max(deepestDiameter, left_height + right_height)

            return max(left_height, right_height) + 1


        
        recurse(root)

        return deepestDiameter
        