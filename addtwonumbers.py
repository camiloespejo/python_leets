class ListNode:
    def __init__(self, value=0, next=None):
        self.val = value
        self.next = next


l1 = ListNode(2, ListNode(4, ListNode(3)))
l2 = ListNode(5, ListNode(6, ListNode(4)))

l1_list = []
l2_list = []
current_l1 = l1
current_l2 = l2
l1_int = 0
l2_int = 0

power = 1
while current_l1 is not None:
    l1_int = l1_int + (current_l1.val * power)
    power = power * 10
    current_l1 = current_l1.next

power = 1
while current_l2 is not None:
    l2_int = l2_int + (current_l2.val * power)
    power = power * 10
    current_l2 = current_l2.next

sum = l1_int + l2_int
reversed_sum_list = list(str(sum))[::-1]

new_list = ListNode()
current = new_list
for x in reversed_sum_list:
    current.next = ListNode(int(x))
    current = current.next

print(new_list.next)
