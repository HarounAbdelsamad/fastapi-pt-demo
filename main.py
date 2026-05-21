"""
fastapi-pt-demo — Project Tracker demo built on fastapi-production-starter.
Shows: multi-tenant RBAC, audit logs, outgoing webhooks, OTel, feature flags,
       background jobs via JobQueue protocol.
"""
from app.main import create_app
from examples.project_tracker.routers.projects import router as projects_router

app = create_app()
app.include_router(projects_router)
