import logging 
from fastapi import Request 

logger=logging.getLogger('uvicorn.access')



def call_api_gateway(request:Request):
    portal_id=request.path_params['portal_id']
    print(request.path_params)
    if portal_id==str(1):
        raise RedirectUserPortalException()
        #rais RedirectStudentPortalException()
    elif portal_id==str(2):
        raise RedirectTodoPortalException()


class RedirectUserPortalException(Exception):
    pass 

class RedirectTodoPortalException(Exception):
    pass 

