from fastapi import FastAPI,Depends,status,Request
import uvicorn
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import RedirectResponse
from todos import todo_main
from user import user_main
from controller import university 
from gateway.api_router import call_api_gateway,RedirectUserPortalException,RedirectTodoPortalException
app=FastAPI()
app.add_middleware(CORSMiddleware,
                   allow_origins=["*"],
                   allow_credentials=True ,
                   allow_methods=['*'],
                   allow_headers=["*"]
                   )

app.include_router(university.router,
                   dependencies=[Depends(call_api_gateway)],
                   prefix='/user_todo')

@app.exception_handler(RedirectUserPortalException)
def exception_handler_user(request:Request,exc:RedirectUserPortalException):
    return RedirectResponse(url="http://localhost:8000/user_service/user")

@app.exception_handler(RedirectTodoPortalException)
def exception_handler_todo(request,exc:RedirectTodoPortalException):
    return RedirectResponse(url="http://localhost:8000/todo_service/todo")

app.mount('/user_service',user_main.user_app)
app.mount('/todo_service',todo_main.todo_app)


@app.get("/")
async def home():
    return {
        "message":'this is the introduction to microservices'
    }

if __name__=="__main__":
    uvicorn.run("main:app",port=8000,host="127.0.0.1",reload=True)