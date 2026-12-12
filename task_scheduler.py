class Task:

   def __init__(self, task_id, name, priority):
      self.task_id = task_id
      self.name = name
      self.priority = priority

   def __repr__(self):
      return f'[ID:{self.task_id} | {self.name} (P={self.priority})]'


class MaxHeapScheduler:

   def __init__(self):
      self.heap = []

   def _parent(self, i):
      return (i - 1) // 2

   def _left(self, i):
      return 2 * i + 1

   def _right(self, i):
      return 2 * i + 2

   def _heapify_up(self, i):
      while i > 0 and self.heap[self._parent(i)].priority < self.heap[i].priority:
         parent_idx = self._parent(i)
         self.heap[i], self.heap[parent_idx] = self.heap[parent_idx], self.heap[i]
         i = parent_idx

   def _heapify_down(self, i):
      largest = i
      left = self._left(i)
      right = self._right(i)
      n = len(self.heap)

      if left < n and self.heap[left].priority > self.heap[largest].priority:
         largest = left
      if right < n and self.heap[right].priority > self.heap[largest].priority:
         largest = right

      if largest != i:
         self.heap[i], self.heap[largest] = self.heap[largest], self.heap[i]
         self._heapify_down(largest)

   def insert(self, task):
      """إدراج مهمة جديدة في الطابور بتعقيد O(log n)"""
      self.heap.append(task)
      self._heapify_up(len(self.heap) - 1)

   def extract_max(self):
      """استخراج وتنفيذ المهمة ذات الأولوية القصوى بتعقيد O(log n)"""
      if not self.heap:
         return None
      if len(self.heap) == 1:
         return self.heap.pop()
      max_task = self.heap[0]
      self.heap[0] = self.heap.pop()
      self._heapify_down(0)
      return max_task


# تشغيل المحاكاة 
scheduler = MaxHeapScheduler()

tasks = [
   Task(101, 'Background Backup', 2),
   Task(102, 'Kernel Interrupt Handler', 10),
   Task(103, 'UI Render Thread', 7),
   Task(104, 'Disk I/O Flush', 5),
   Task(105, 'Network Packet Sync', 8),
]

for t in tasks:
   scheduler.insert(t)

print('ترتيب تنفيذ المهام حسب الأولوية (EXTRACT-MAX):')
while scheduler.heap:
   current = scheduler.extract_max()
   print(f'Executing -> {current}')
