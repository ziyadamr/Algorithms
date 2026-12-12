from collections import defaultdict, deque


def find_shortest_ladder(begin_word, end_word, word_list):
   word_set = set(word_list)
   if end_word not in word_set or len(begin_word) != len(end_word):
      return []
# بناء قاموس الأنماط الوسيطة لتسريع إيجاد الكلمات المجاورة 
   L = len(begin_word)
   pattern_map = defaultdict(list)
   for word in word_set:
      for i in range(L):
         pattern = word[:i] + '*' + word[i + 1 :]
         pattern_map[pattern].append(word)
   # طابور BFS يخزن (الكلمة الحالية، المسار الكامل للوصول إليها)
   queue = deque([(begin_word, [begin_word])])
   visited = {begin_word}
   while queue:
      current_word, path = queue.popleft()
      for i in range(L):
         pattern = current_word[:i] + '*' + current_word[i + 1 :]
         for neighbor in pattern_map[pattern]:
            if neighbor == end_word:
               return path + [end_word]
            if neighbor not in visited:
               visited.add(neighbor)
               queue.append((neighbor, path + [neighbor]))
         # تفريغ القائمة لمنع إعادة فحص نفس النمط مستقبلاً
         pattern_map[pattern] = []
   return []


# تجربة الخوارزمية على قائمة كلمات
words = ['hot', 'dot', 'dog', 'lot', 'log', 'cog', 'hit']
start = 'hit'
target = 'cog'

ladder = find_shortest_ladder(start, target, words)

if ladder:
   print(f"أقصر سلم كلمات من '{start}' إلى '{target}' (طول المسار: {len(ladder)}):")
   print(' -> '.join(ladder))
else:
   print('لا يوجد مسار صالح بين الكلمتين.')
