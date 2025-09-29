from fastapi import FastAPI,Depends,status 
from routes import users 
import uvicorn 


user_app=FastAPI()
user_app.include_router(users.user_router)


@user_app.get('/')
async def home():
    return {
        'message':'welcome to the user app'
    }
    
if __name__=="__main__":
    uvicorn.run("user_main:user_app",port=8001,host="127.0.0.1",reload=True)