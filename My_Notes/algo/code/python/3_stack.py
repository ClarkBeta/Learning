import importlib

# 动态导入链表模块
module = importlib.import_module('2_linklist')
link_list = getattr(module, 'LinkedList')


class Stack:
    """基于列表的栈实现"""
    
    def __init__(self):
        self.items = []  # 用列表存储数据
    
    def push(self, item):
        """入栈：添加到末尾"""
        self.items.append(item)
    
    def pop(self):
        """出栈：从末尾弹出"""
        if self.is_empty():
            raise IndexError("栈为空，无法弹出")
        return self.items.pop()
    
    def peek(self):
        """查看栈顶元素（不弹出）"""
        if self.is_empty():
            raise IndexError("栈为空，无法查看栈顶")
        return self.items[-1]
    
    def is_empty(self):
        """判断栈是否为空"""
        return len(self.items) == 0
    
    def size(self):
        """返回栈的大小"""
        return len(self.items)
    
    def __str__(self):
        """方便打印查看（栈顶在右）"""
        return f"Stack({self.items})"


class LinkStack:
    """基于链表的栈实现（头插法）"""
    
    def __init__(self):
        self._list = link_list()  # 底层链表
        self._size = 0            # 栈大小
    
    def push(self, item):
        """入栈：在链表头部插入"""
        self._list.insert_before(0, item)
        self._size += 1
    
    def pop(self):
        """出栈：删除头部节点并返回数据"""
        if self._size == 0:
            raise IndexError("pop from empty stack")
        
        item = self._list.head.data       # 获取栈顶数据
        self._list.head=self._list.head.next     # 删除头节点
        self._size -= 1
        return item
    
    def peek(self):
        """查看栈顶元素（不弹出）"""
        if self._size == 0:
            raise IndexError("peek from empty stack")
        return self._list.head.data
    
    def is_empty(self):
        """判断栈是否为空"""
        return self._size == 0
    
    def size(self):
        """返回栈的大小"""
        return self._size
    def __str__(self):
        """打印栈（从栈顶到栈底）"""
        if self.is_empty():
            return "LinkStack(空)"
        
        items = []
        current = self._list.head
        while current:
            items.append(str(current.data))
            current = current.next
        return f"LinkStack(栈顶→{'→'.join(items)})"
    
if __name__ =='__main__':
    stack=LinkStack()
    for i in range(9):
        stack.push(i)
    print(stack)
    for i in range(3):
        stack.pop()
    print(stack)