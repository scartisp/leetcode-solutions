# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    maxDiameter = 0
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        def recur(node) -> int:
            if not node:
                return 0
            
            leftTree = recur(node.left)
            rightTree = recur(node.right)

            self.maxDiameter = max(self.maxDiameter, leftTree+rightTree)
            return max(leftTree,rightTree)+1

        recur(root)
        return self.maxDiameter


