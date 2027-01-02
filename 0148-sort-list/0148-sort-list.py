class Solution:
    def sortList(self, head):
        if not head or not head.next:
            return head

        slow, fast = head, head.next
        while fast and fast.next:
            slow, fast = slow.next, fast.next.next

        mid, slow.next = slow.next, None
        a = self.sortList(head)
        b = self.sortList(mid)

        dummy = tail = ListNode(0)

        while a and b:
            if a.val < b.val:
                tail.next, a = a, a.next
            else:
                tail.next, b = b, b.next
            tail = tail.next

        tail.next = a or b
        return dummy.next