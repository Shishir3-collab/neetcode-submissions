# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:

        queue = []
        queue.append(root)
        res = []
        while queue:
            if not root:
                return []
            n = len(queue)
            lvl = []

            for _ in range(n):
                node = queue.pop(0)
                lvl.append(node.val)
            
                if node.left:
                    queue.append(node.left)
            
                if node.right:
                    queue.append(node.right)

            res.append(lvl)
        
        return res
                




        