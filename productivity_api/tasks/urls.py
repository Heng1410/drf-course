from rest_framework.routers import DefaultRouter

from .views import TaskViewSet, ProjectViewSet, CommentViewSet, AttachmentViewSet

router = DefaultRouter()

router.register(
    "tasks",TaskViewSet,basename="tasks",
)
router.register("projects",ProjectViewSet,basename="project")

router.register("comments",CommentViewSet,basename="comment")

router.register("attachments",AttachmentViewSet,basename="attachment")

urlpatterns = router.urls