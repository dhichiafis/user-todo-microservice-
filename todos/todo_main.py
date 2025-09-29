from fastapi import FastAPI,Depends
import uvicorn      
from routes.todos import todo_router
    
todo_app=FastAPI()
todo_app.include_router(todo_router,prefix='/todos',tags=['todos'])

@todo_app.get('/')
async def home():
    return {"message":'todos home page'}


if __name__=="__main__":
    uvicorn.run("todo_main:todo_app",host="127.0.0.1",port=8002,reload=True)