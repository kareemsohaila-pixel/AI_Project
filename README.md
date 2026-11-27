# 🧩 AI_Project — AI Maze Solver

مشروع ذكاء اصطناعي بلغة Python لحل المتاهات (`Grid`) من نقطة البداية (`S`) للهدف (`G`) مع تجنب العوائق والحوائط، وعرض حركة الخلايا اللي اتزارت والمسار النهائي في واجهة رسومية (`Tkinter GUI`) مع حساب أهم مقاييس البحث.

## 🔍 خوارزميات البحث الموجودة في المشروع

* **BFS (`bfs.py` — `bfs_search`):** بحث بالعرض خطوة بمستوى باستخدام طابور (`Queue`).
* **DFS (`dfs.py` — `dfs_search`):** بحث بالعمق في المسارات أولاً باستخدام مكدس (`Stack`).
* **UCS (`ucs.py` — `ucs_search`):** يختار المسار الأقل تكلفة تراكمية أولاً باستخدام طابور أولوية (`Priority Queue`).
* **IDDFS (`iddfs.py` — `iddfs_search`):** بحث بالعمق المتكرر بزيادة حد العمق تدريجياً.
* **Greedy (`greedy.py` — `greedy_best_first_search`):** يختار الأقرب للهدف حسب دالة تقديرية `Manhattan Distance` ($h(n)$).
* **A\* (`astar.py` — `astar_search`):** يجمع بين التكلفة الفعلية والـ heuristic باستخدام $f(n) = g(n) + h(n)$.

كل دالة بترجع `(path, visited_order, stats)` بحيث `stats` بيضم تفاصيل زي `found`، `start`، `goal`، `path_steps`، `visited_count`، `pushed_count`، `total_cost`، و`time_ms`.

## 📁 ملفات المشروع

* `bfs.py`
* `dfs.py`
* `ucs.py`
* `iddfs.py`
* `greedy.py`
* `astar.py`
* `gui.py`
* `main.py`
* `README.md`

## 🚀 طريقة التشغيل

تأكدي إن كل الملفات في نفس الفولدر (`AI_Project`) وبعدين شغّلي:

```bash
python main.py
