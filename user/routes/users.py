from fastapi import APIRouter,status,Depends 

user_router=APIRouter(tags=['user'])

@user_router.post('/new')
async def create_new_user():
    return {'message':'user created successfully'}
@user_router.post('/token')
async def login_access_token():
    return {'message':'user logged in successfully'}

@user_router.get('/{id}')
async def get_user(id:int):
    return {'message':'the current user returned successfully'}