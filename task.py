from executor import TaskExecutor   
import os   
import datetime   
from typing import Callable, Optional, Any   
import uuid   


class TaskStatus:   
    PENDING = 'pending'   
    RUNNING = 'running'   
    COMPLETED = 'completed'   
    FAILED = 'failed'   



class Task:   
    def __init__(self, name: str, func: Callable, *args, **kwargs):   
        self.id = str(uuid.uuid4())   
        self.name = name   
        self.func = func   
        self.args = args   
        self.kwargs = kwargs   
        self.status = TaskStatus.PENDING   
        self.result = None   
        self.error = None   
        self.created_at = datetime.datetime.now()   
        self.started_at = None   
        self.completed_at = None   

    def run(self) -> Any:   
        self.status = TaskStatus.RUNNING   
        self.started_at = datetime.datetime.now()   
        try:   
            self.result = self.func(*self.args, **self.kwargs)   
            self.status = TaskStatus.COMPLETED   
        except Exception as e:   
            self.error = str(e)   
            self.status = TaskStatus.FAILED   
        finally:   
            self.completed_at = datetime.datetime.now()   
        return self.result   

    def get_duration(self) -> Optional[float]:   
        if self.started_at and self.completed_at:   
            return (self.completed_at - self.started_at).total_seconds()   
        return None   

    def to_dict(self) -> dict:   
        return {   
            'id': self.id,   
            'name': self.name,   
            'status': self.status,   
            'result': self.result,   
            'error': self.error,   
            'created_at': str(self.created_at),   
            'duration': self.get_duration(),   
        }   
