from fastapi import APIRouter
from app.api.v1.endpoints import auth, clients, memberships, access, pos, users, roles

api_router = APIRouter()
api_router.include_router(auth.router, prefix="/auth", tags=["auth"])
api_router.include_router(clients.router, prefix="/clients", tags=["clients"])
api_router.include_router(memberships.router, prefix="/memberships", tags=["memberships"])
api_router.include_router(access.router, prefix="/access", tags=["access"])
api_router.include_router(pos.router, prefix="/pos", tags=["pos"])
api_router.include_router(users.router, prefix="/users", tags=["users"])
api_router.include_router(roles.router, prefix="/roles", tags=["roles"])
