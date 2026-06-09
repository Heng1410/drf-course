from rest_framework import permissions

class IsProjectOwnerOrReadOnly(permissions.BasePermission):
    """"
    Customer permisssion to only allow owners of a project to edit or delete it
    """
    
    def has_object_permission(self, request, view, obj):
        # read permission to allow to any requests 
        if request.method in permissions.SAFE_METHODS:
            return True
        
        # write permissions are only allowed the owner
        return obj.owner == request.user
    
class IsAssignedUserOrReadOnly(permissions.BasePermission):
    # custom permission to only allow assigned user of a task  to edit it
    def has_object_permission(self, request, view, obj):
        # read  permissions are allow to any request
        if request.method in permissions.SAFE_METHODS:
            return True
        # permissions are only allow to the assigned User
        return obj.assigned_to == request.user