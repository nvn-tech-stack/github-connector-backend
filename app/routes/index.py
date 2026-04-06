from app.routes.oauth import router as oauth_router
from app.routes.github import router as github_router
from fastapi import APIRouter,Depends


router=APIRouter()


router.include_router(oauth_router,prefix="/auth" ,tags=["Oauth"])
router.include_router(github_router,prefix="/github" ,tags=["Github"])




