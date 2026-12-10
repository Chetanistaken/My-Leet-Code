class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        if head is None:
            return None

        copies = {}
        curr = head

        # Create cloned nodes
        while curr:
            copies[curr] = Node(curr.val)
            curr = curr.next

        # Connect cloned nodes
        curr = head

        while curr:
            copies[curr].next = copies.get(curr.next)
            copies[curr].random = copies.get(curr.random)
            curr = curr.next

        return copies[head]
        