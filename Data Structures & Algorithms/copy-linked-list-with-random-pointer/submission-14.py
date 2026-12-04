"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        if not head: return None
        node = head
        while node:
            next = node.next
            node.next = Node(node.val)
            node.next.next = next
            node = node.next.next

        node = head
        while node:
            copy = node.next
            if node.random:
                copy.random = node.random.next
            node = node.next.next
        
        node, copyhead = head, head.next
        while node:
            copy = node.next
            node.next = copy.next
            copy.next = node.next.next if node.next else None
            node = node.next

        return copyhead

