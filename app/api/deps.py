from fastapi import Request, HTTPException, Depends
from app import repositories

async def get_current_user(request: Request):
    session_id = request.cookies.get("session_id")
    if not session_id:
        raise HTTPException(status_code=401, detail="Not authenticated")
    
    user_id = await repositories.session.get_user_id_from_session(session_id)
    if not user_id:
        raise HTTPException(status_code=401, detail="Invalid or expired session")
    
    user = await repositories.user.get_by_id(user_id) 
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    return user