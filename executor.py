from task import Task, TaskStatus   
import concurrent.futures   
import threading   
from typing import List, Callable   
import logging   
import time   


class TaskExecutor:   
    def __init__(self, max_workers: int = 4):   
        self.max_workers = max_workers   
        self.executor = None   
        self.futures = {}   
        self.lock = threading.Lock()   
        self.logger = logging.getLogger('TaskExecutor')   

    def start(self):   
        self.executor = concurrent.futures.ThreadPoolExecutor(max_workers=self.max_workers)   
        self.logger.info('Executor started with %d workers', self.max_workers)   

    def stop(self):   
        if self.executor:   
            self.executor.shutdown(wait=True)   
            self.logger.info('Executor stopped')   

    def submit(self, task: Task) -> concurrent.futures.Future:   
        if not self.executor:   
            self.start()   
        future = self.executor.submit(task.run)   
        with self.lock:   
            self.futures[task.id] = future   
        return future   

    def submit_batch(self, tasks: List[Task]) -> List[concurrent.futures.Future]:   
        return [self.submit(task) for task in tasks]   

    def wait_all(self, timeout: float = None):   
        futures = list(self.futures.values())   
        concurrent.futures.wait(futures, timeout=timeout)   

    def get_completed_count(self) -> int:   
        count = 0   
        for future in self.futures.values():   
            if future.done():   
                count += 1   
        return count   

    def cancel_task(self, task_id: str) -> bool:   
        future = self.futures.get(task_id)   
        if future and not future.done():   
            return future.cancel()   
        return False   
