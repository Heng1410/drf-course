from rest_framework.exceptions  import APIException

class TaskAlreadyCompleted(APIException):
    status_code = 400
    
    default_detail = (
        "task is already completed"
    )
    
    default_code = 'task_completed'
    
class TaskAlreadyCompleted(APIException):
    status_code = 400
    default_detail = "Task is already completed."
    default_code = "task_completed"