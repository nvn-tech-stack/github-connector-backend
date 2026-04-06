from fastapi import APIRouter,Depends, HTTPException,status
from fastapi.responses import RedirectResponse
from app.configs.env import env
from app.validations.github import CreateRepo ,CreateIssues,CreatePullRequest
from app.utils.helper import github_request


router=APIRouter()

@router.get("/user")
async def get_user(token:str):
    url=f"{env.github_api_url}/user"
    res= await github_request("GET",token,url)
    return res

@router.get("/user/repos")
async def get_repos(token:str):
   url=f"{env.github_api_url}/user/repos"
   res= await github_request("GET",token,url)
   return res

@router.post("/user/repos")
async def create_repo(data:CreateRepo,token:str):

   url=f"{env.github_api_url}/user/repos"
   res= await github_request("POST",token,url,data.model_dump())
   error = None
   if "errors" in res and len(res["errors"]) > 0:
        error = res["errors"][0]["message"]
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST,detail=error)
   return res

@router.post("/repos/{owner}/{repo}/issues")
async def create_repo_issues(data:CreateIssues,owner:str,repo:str,token:str):
   url=f"{env.github_api_url}/repos/{owner}/{repo}/issues"
   res= await github_request("POST",token,url,data.model_dump())
   return res

@router.get("/repos/{owner}/{repo}/issues")
async def get_repo_issues(owner:str,repo:str,token:str):
   url=f"{env.github_api_url}/repos/{owner}/{repo}/issues"
   res= await github_request("GET",token,url)
   return res

@router.post("/repos/{owner}/{repo}/pulls")
async def create_pull_requests(data:CreatePullRequest,owner:str,repo:str,token:str):
   url=f"{env.github_api_url}/repos/{owner}/{repo}/pulls"
   res= await github_request("POST",token,url,data.model_dump())
   error = None
   if "errors" in res and len(res["errors"]) > 0:
        error = res["errors"][0]["message"]
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST,detail=error)
   return res

@router.get("/repos/{owner}/{repo}/pulls")
async def get_pull_requests(owner:str,repo:str,token:str):
   url=f"{env.github_api_url}/repos/{owner}/{repo}/pulls"
   res= await github_request("GET",token,url)
   return res

   