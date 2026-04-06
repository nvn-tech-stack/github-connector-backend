import httpx
from fastapi import HTTPException ,status



async def github_request(method:str,token:str,url:str,data:dict=None):
    print("user----->",url)
    print("method----->",method)
    headers={
        "Accept":"application/json",
        "Authorization":f"Bearer {token}"
    }

    async with httpx.AsyncClient() as client:
        if method=="GET":
            res=await client.get(url,headers=headers)
        elif method=="POST":
            res=await client.post(url,headers=headers,json=data)
        elif method=="PUT":
            res=await client.put(url,headers=headers,json=data)
        elif method=="DELETE":
            res=await client.delete(url,headers=headers)
        else:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail="Mehtod not found")

    return res.json()


 