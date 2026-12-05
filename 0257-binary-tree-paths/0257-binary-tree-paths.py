# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def binaryTreePaths(self, root: TreeNode | None) -> list[str]:
        res = []
        
        def dfs(node: TreeNode | None, path: str):
            if not node:
                return
            
            # Append current node value to the path
            path += str(node.val)
            
            # If it's a leaf node, save the completed path
            if not node.left and not node.right:
                res.append(path)
                return
            
            # Otherwise, continue exploring left and right subtrees
            path += "->"
            dfs(node.left, path)
            dfs(node.right, path)
            
        dfs(root, "")
        return res