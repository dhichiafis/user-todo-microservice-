from fastapi import APIRouter,Depends,status,HTTPException

todo_router=APIRouter(tags=['todos'])


@todo_router.post('/new')
async def create_new_todo():
    return {'message':'new todo created successfully'}


@todo_router.get('/all')
async def get_all_todos():
    return {'message':'all todos'}


@todo_router.get('/{id}')
async def get_todo(id:int):
    return {'message':f"todo with id {id}"}


