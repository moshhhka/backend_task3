from api.auth import router as auth_router
from api.comments import router as comments_router
from api.tasks import router as tasks_router

__all__ = (
	auth_router,
	comments_router,
	tasks_router,
)
