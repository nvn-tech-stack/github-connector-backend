from pydantic import BaseModel,Field



class CreateRepo(BaseModel):
    name:str=Field(...,min_digits=5,max_length=120)
    description:str=Field(None,min_digits=5,max_length=120)
    private:bool=Field(False)

class CreateIssues(BaseModel):
    title:str=Field(...,min_digits=5,max_length=120)
    body:str=Field(None,min_digits=5,max_length=120)

class CreatePullRequest(BaseModel):
    title:str=Field(...,min_digits=5,max_length=120)
    head:str=Field(...,min_digits=5,max_length=120)
    base:str=Field(...,min_digits=5,max_length=120)
    body:str=Field(None,min_digits=5,max_length=120)






