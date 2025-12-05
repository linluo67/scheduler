from task import Task, TaskStatus   
import threading   
import time   
from typing import List, Optional, Dict   
import heapq   
from datetime import datetime   


class Scheduler:   
    def __init__(self, max_workers: int = 4):   
        self.tasks: Dict[str, Task] = {}   
        self.queue = []   
        self.max_workers = max_workers   
        self.running = False   
        self.lock = threading.Lock()   



    def add_task(self, task: Task, priority: int = 0) -> str:   
        with self.lock:   
            self.tasks[task.id] = task   
            heapq.heappush(self.queue, (priority, task.id))   
        return task.id   

    def get_task(self, task_id: str) -> Optional[Task]:   
        return self.tasks.get(task_id)   

    def get_all_tasks(self) -> List[Task]:   
        return list(self.tasks.values())   

    def get_pending_tasks(self) -> List[Task]:   
        return [t for t in self.tasks.values() if t.status == TaskStatus.PENDING]   

    def get_running_tasks(self) -> List[Task]:   
        return [t for t in self.tasks.values() if t.status == TaskStatus.RUNNING]   

    def start(self):   
        self.running = True   
        while self.running and self.queue:   
            with self.lock:   
                if self.queue:   
                    _, task_id = heapq.heappop(self.queue)   
                    task = self.tasks.get(task_id)   
                    if task:   
                        task.run()   

    def stop(self):   
        self.running = False   

    def clear(self):   
        with self.lock:   
            self.tasks.clear()   
            self.queue.clear()   

    def get_stats(self) -> dict:   
        pending = len(self.get_pending_tasks())   
        running = len(self.get_running_tasks())   
        completed = len([t for t in self.tasks.values() if t.status == TaskStatus.COMPLETED])   
        failed = len([t for t in self.tasks.values() if t.status == TaskStatus.FAILED])   
        return {   
            'total': len(self.tasks),   
            'pending': pending,   
            'running': running,   
            'completed': completed,   
            'failed': failed,   
        }   
