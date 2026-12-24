# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:


        current = root

        if p.val < current.val and q.val < current.val:
            return self.lowestCommonAncestor(current.left, p, q)
            
        if p.val > current.val and q.val > current.val:
            return self.lowestCommonAncestor(current.right, p, q)
            
        else:
            return current


		































        
        # current = root

        # while current is not None: 
        #     if p.val < current.val and q.val < current.val:
        #         current = current.left
        #     elif p.val > current.val and q.val > current.val:
        #         current = current.right
        #     else:
        #         return current

            

        # if p.val > root.val and q.val > root.val:
        #     return self.lowestCommonAncestor(root.right, p, q)
        # if p.val < root.val and q.val < root.val:
        #     return self.lowestCommonAncestor(root.left, p, q)
        # else:
        #     return root




            