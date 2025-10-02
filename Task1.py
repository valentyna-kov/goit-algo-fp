'''
Завдання 1. Структури даних. Сортування. Робота з однозв'язним списком
Для реалізації однозв'язного списку (приклад реалізації можна взяти з конспекту) необхідно:
написати функцію, яка реалізує реверсування однозв'язного списку, змінюючи посилання між вузлами;
розробити алгоритм сортування для однозв'язного списку, наприклад, сортування вставками або злиттям;
написати функцію, що об'єднує два відсортовані однозв'язні списки в один відсортований список.
'''

class Node:
    def __init__(self, data=None) -> None:
        self.data = data
        self.next = None

class LinkedList:
    def __init__(self) -> None:
        self.head = None

    def insert_at_end(self, data: int) -> None:
        ''' 
            Insert a new node with the given data at the end of the list 
            Args:
                data (int): data to insert
            Returns: None
        '''
        if not self.head:
            self.head = Node(data)
        else:
            cur = self.head
            while cur.next:
                cur = cur.next
            cur.next = Node(data)
            
    def insert_at_beginning(self, data: int)-> None:
        '''
            Insert a new node with the given data at the beginning of the list
            Args:
                data (int): data to insert
            Returns: None
        '''
        new_node = Node(data)
        new_node.next = self.head
        self.head = new_node

    def insert_after(self, prev_node: Node, data: int) -> None:
        '''
            Insert a new node with the given data after the given previous node
            Args:
                prev_node (Node): previous node after which the new node will be inserted
                data (int): data to insert
            Returns: None
        '''
        if prev_node is None:
            print("The given previous node must be in LinkedList.")
            return
        new_node = Node(data)
        new_node.next = prev_node.next
        prev_node.next = new_node

    def search_element(self, data: int) -> Node | None:
        '''
            Search for the first node with the given data and return it
            If it is not found, then return None
            Args:
                data (int): data to search
            Returns:
                Node | None: node with the given data or None if it is not found
        '''
        cur = self.head
        while cur:
            if cur.data == data:
                return cur
            cur = cur.next
        return None
    
    def insert_after_value(self, target_data: int, data: int) -> None:
        '''
            Insert a new node with the given data after the first node with the target_data
            if  the target_data is not found, insert at the end of the list
            Args:
                target_data (int): data after which the new node will be inserted
                data (int): data to insert
            Returns: None
        '''
        found_node = self.search_element(target_data)
        if found_node:
            new_node = Node(data)
            new_node.next = found_node.next
            found_node.next = new_node
        else:
            self.insert_at_end(data)

    def delete_node(self, data: int) -> None:
        '''
            Delete the first node with the given data
            Args:
                data (int): data of the node to delete
            Returns: None
        '''
        cur = self.head
        if cur and cur.data == data:
            self.head = cur.next
            cur = None
            return
        prev = None
        while cur and cur.data != data:
            prev = cur
            cur = cur.next
        if cur is None:
            return
        prev.next = cur.next
        cur = None
    
    def reverse(self) -> None:
        '''
            Reverse the linked list
        '''
        prev = None
        current = self.head
        while current:
            next_node = current.next
            current.next = prev
            prev = current
            current = next_node
        self.head = prev

    @staticmethod
    def _middle_prev(head: Node) -> Node:
        """
            Returns the node before the middle (to split the list into two parts).
            For 2 elements, it returns the head - the left part will have 1 element
            Args:
                head (Node): head of the linked list
            Returns:
                Node: node before the middle
        """
        if not head or not head.next:
            return head
        
        part1 = head
        part2 = head
        prev = head
        while part2 and part2.next:
            prev = part1
            part1 = part1.next
            part2 = part2.next.next
        return prev

    @staticmethod
    def _merge(a: Node | None, b: Node | None) -> Node | None:
        '''
            Merges two sorted linked lists and returns the head of the merged list
            Args:
                a (Node | None): head of the first sorted linked list
                b (Node | None): head of the second sorted linked list
            Returns:
                Node | None: head of the merged sorted linked list
        '''
        result = Node()
        tail = result
        while a and b:
            if a.data <= b.data:
                tail.next = a
                a = a.next
            else:
                tail.next = b
                b = b.next
            tail = tail.next
        tail.next = a if a else b
        return result.next

    @staticmethod
    def _merge_sort(head: Node | None) -> Node | None:
        '''
            Sort the linked list using merge sort algorithm
            Args:
                head (Node | None): head of the linked list
            Returns:
                Node | None: head of the sorted linked list
        '''
        # already sorted
        if head is None or head.next is None:
            return head

        # divide the list into two halves
        mid_node = LinkedList._middle_prev(head)
        right_head = mid_node.next
        mid_node.next = None  # split the list into two halves
        left_head = head

        # recursively sort the halves
        #left_sorted = LinkedList._merge_sort(left_head)
        #right_sorted = LinkedList._merge_sort(right_head)

        # merge the sorted halves
        return LinkedList._merge(LinkedList._merge_sort(left_head),  LinkedList._merge_sort(right_head))

    def sort(self) -> None:
        '''
            Sort the linked list using merge sort algorithm
        '''
        self.head = self._merge_sort(self.head)
    
    def merged_sort(self, other: 'LinkedList') -> 'LinkedList':
        '''
            Merges two sorted linked lists and returns a new sorted linked list
            Args:
                other (LinkedList): another linked list to be merged with the current list
            Returns:
                LinkedList: new linked list containing the merged elements
        '''
        result = LinkedList()
        result.head = self._merge(self.head, other.head)
        return result


    def print_list(self, mode:str='horizontal') -> None:
        '''
            Print the linked list
        '''
        current = self.head
        while current:
            if mode == 'horizontal':
                print(current.data, end=" -> " if current.next else "\n")
            else:   
                print(current.data)
            current = current.next

if __name__ == "__main__":
    ll = LinkedList()
    ll.insert_at_end(4)
    ll.insert_at_end(5)
    ll.insert_at_end(3)
    ll.insert_at_end(17)
    ll.insert_at_end(27)
    ll.insert_at_end(3)
    ll.insert_at_end(1)
    print('-' * 20)
    print("Initial list:")
    ll.print_list()
    print('-' * 20)
    print("After inserting elements beginning:")
    ll.insert_at_beginning(12)
    ll.print_list()
    print('-' * 20) 
    print("After inserting elements after a given node and after a given value:")
    ll.insert_after(ll.head.next.next, 1.5)
    ll.insert_after_value(5, 22)
    ll.insert_after_value(50, 22)
    ll.print_list()
    print('-' * 20)
    print("After deleting 1.5:")
    ll.delete_node(1.5)
    ll.print_list()
    print('-' * 20)
    print("After reversing the list:")
    ll.reverse()
    ll.print_list()
    print('-' * 20) 
    seek_data = 12
    print(f"Searching for element {seek_data}:")
    found_node = ll.search_element(seek_data)
    if found_node:
        print(f"Element {found_node.data} found in the list.")
    else:
        print(f"Element {seek_data} not found in the list.")
    print('-' * 20)
    seek_data = 120
    print(f"Searching for element {seek_data}:")
    found_node = ll.search_element(seek_data)
    if found_node:
        print(f"Element {found_node.data} found in the list.")
    else:
        print(f"Element {seek_data} not found in the list.")
    print('-' * 20)
    print("Sorting the list with merge sort:")
    ll.sort()
    ll.print_list()
    ll2 = LinkedList()
    ll2.insert_at_end(24)
    ll2.insert_at_end(16)
    ll2.insert_at_end(8)
    ll2.insert_at_end(10)
    ll2.insert_at_end(15)
    ll2.insert_at_end(27)
    print('-' * 20)
    print("Initial list2:")
    ll2.print_list() 
    print('-' * 20)
    print("Sorting the list2 with merge sort:")
    ll2.sort()
    ll2.print_list()
    print('-' * 20)
    ll3 = ll.merged_sort(ll2)
    print("Merging two sorted lists into a new sorted list3:")
    ll3.print_list()
    print('-' * 20)