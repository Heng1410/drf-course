from django_filters.rest_framework import DjangoFilterBackend
from rest_framework import viewsets,filters
from .models import Task, Project, Comment, Attachment
from .serializers import TaskSerializer,ProjectSerializer, CommentSerializer, AttachmentSerializer
from rest_framework.permissions import IsAuthenticated
from .permissions import IsProjectOwnerOrReadOnly,IsAssignedUserOrReadOnly
from django.views.decorators.cache import cache_page
from django.utils.decorators import method_decorator
from .tasks import notify_task_created
from .selectors import task_list, project_list, comment_list, attachment_list
from .services import task_create
from .mixins import AuthenticatedViewSetMixin, SearchOrderingFilterMixin

@method_decorator(cache_page(60), name="list")  # cache list view for 60 seconds
class TaskViewSet(AuthenticatedViewSetMixin,SearchOrderingFilterMixin, viewsets.ModelViewSet):
    queryset = task_list()
    serializer_class = TaskSerializer
    permission_classes = [
        *AuthenticatedViewSetMixin.permission_classes,
        IsAssignedUserOrReadOnly
    ]
    
    filterset_fields = ["project","assigned_to","completed"]
    
    search_fields = ["title","description"]
    
    ordering_fields = ["created_at","updated_at","title","completed"]
    
    ordering = ["-created_at"]
    
    def perform_create(self,serializer):
        
        data = serializer.validated_data
        task = task_create(user=self.request.user,data=data)
        serializer.instance = task
        
        notify_task_created.delay(task.id)
        
    


@method_decorator(cache_page(60), name="list")  # cache list view for 60 seconds    
class ProjectViewSet(AuthenticatedViewSetMixin,
    SearchOrderingFilterMixin,
viewsets.ModelViewSet):
    queryset = project_list()
    serializer_class = ProjectSerializer
    permission_classes = [
        *AuthenticatedViewSetMixin.permission_classes,
        IsProjectOwnerOrReadOnly,
    ]
    filter_fields = [
        "owner"
    ]
    
    search_fields = [
        "name",
        "description"
    ]
    
    ordering_fields = [
        "created_at",
        "updated_at",
        "name"
    ]
    
    ordering = [
        "-created_at"
    ]
    
    def perform_create(self,serializer):
        serializer.save(owner = self.request.user)


@method_decorator(cache_page(60), name="list")  # cache list view for 60 seconds   
class CommentViewSet(  AuthenticatedViewSetMixin,
    SearchOrderingFilterMixin,viewsets.ModelViewSet):
    queryset = comment_list()
    serializer_class = CommentSerializer
    permission_classes = [IsAuthenticated]
    
    filter_backends = [
        DjangoFilterBackend,
        filters.SearchFilter,
        filters.OrderingFilter
    ]
    
    filterset_fields = ['task','author']
    search_fields = ['text']
    ordering_fields = ['created_at']
    ordering = ['-created_at']
    
    def perform_create(self, serializer):
        serializer.save(author=self.request.user)
        
class AttachmentViewSet(viewsets.ModelViewSet):
    queryset = attachment_list()
    serializer_class = AttachmentSerializer
    permission_classes = [IsAuthenticated]
    
    def perform_create(self,serializer):
        serializer.save()