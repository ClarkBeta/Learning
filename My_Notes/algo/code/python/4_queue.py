import importlib

# 动态导入链表模块
module = importlib.import_module('2_linklist')
link_list = getattr(module, 'LinkedList')


class queue:
    def __init__(self,size):
        self._item=[]
    def enqueue(self,data):
        self._item.append(data)
    def dequeue(self):
        if self.is_empty():
            return IndexError
        else:
            return self._item.popleft()
    def is_empty(self):
        return len(self._item)==0
    def __str__(self):
        return f"Queue(list({list(self.items)}))"
class linked_queue:
    def __init__(self):
        pass