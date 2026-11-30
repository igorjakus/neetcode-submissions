class Node:
    def __init__(self, key, value, prev=None, next=None):
        self.key = key
        self.value = value
        self.prev = prev
        self.next = next

class LRUCache:
    def __init__(self, capacity: int):
        self.capacity = capacity
        self.size = 0
        self.cache = {}
        self.first_node = None
        self.last_node = None

    def get(self, key: int) -> int:
        if key in self.cache:
            node = self.cache[key] 
            
            # move to the end
            self.delete(node)
            self.append(node)
        
            return node.value
        
        return -1 

    def put(self, key: int, value: int) -> None:
        if key in self.cache:
            node = self.cache[key]
            node.value = value

            # move to the end
            self.delete(node)
            self.append(node)
    
        else:
            if self.size == self.capacity:
                del self.cache[self.first_node.key]
                self.popleft() # make space 

            # add latest cached value
            node = Node(key, value)
            self.append(node)
            self.cache[key] = node
    
    def delete(self, node: Node):
        if self.first_node == node:
            self.popleft()
        
        elif self.last_node == node:
            self.last_node = self.last_node.prev
            self.size -= 1
        
        else:
            node.prev.next = node.next
            node.next.prev = node.prev
            self.size -= 1
    
    def append(self, node: Node):
        # assuming node not in remaining list
        node.next = None

        if self.first_node is None:
            self.first_node = node
            self.last_node = node
        else:
            node.prev = self.last_node
            self.last_node.next = node
            self.last_node = node

        self.size += 1

    def popleft(self) -> None:
        if self.first_node == self.last_node:
            self.first_node = None
            self.last_node = None
        else:    
            self.first_node = self.first_node.next
            self.first_node.prev = None
        self.size -= 1