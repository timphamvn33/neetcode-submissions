# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        queue = deque([(root, root.val)])
        count = 0
        if not root:
            return 0
        while queue:
            
            for _ in range(len(queue)): 
                node, max_root = queue.popleft()
                if node.val >= max_root:
                    count += 1
                max_root = max(max_root, node.val)
                if node.left:
                    queue.append([node.left, max_root])
                if node.right:
                    queue.append([node.right, max_root])

        return count
        