from fastapi import APIRouter
from fastapi.responses import RedirectResponse
from app.configs.env import env
import httpx


router=APIRouter()


@router.get("/github/login")
def github_login():
    redirect_url=f"{env.github_base_url}/login/oauth/authorize?client_id={env.github_client_id}&scope=repo"
    return RedirectResponse(redirect_url)

@router.get("/github/callback")
async def github_callback(code:str):
    async with httpx.AsyncClient() as client:
     res= await client.post(
        f"{env.github_base_url}/login/oauth/access_token",
        headers={"Accept":"application/json"},
        data={
           "client_id":env.github_client_id,
           "client_secret":env.github_client_secret,
           "code":code
        }

     )
     data=res.json()
     access_token=data.get("access_token")
    redirect_url=f"{env.frontend_url}/oauth_success/?g_token={access_token}"
    return RedirectResponse(redirect_url)



 
 
   