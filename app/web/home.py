from fastapi import APIRouter, Request, Response, Depends
from app.templates import template
from app.services.home import home
from app.core.JWT import get_current_user
from sqlalchemy.ext.asyncio import AsyncSession
from app.db.dependencies import get_db

router = APIRouter()

@router.get("/")
async def home_page(request: Request, response: Response, db: AsyncSession = Depends(get_db)):
    home_text = await home()

    token = request.cookies.get("access_token")
    if not token:
        user = []
    else: 
        user = await get_current_user(token, db)
    
    return template.TemplateResponse(request, name="home.html", context={"text": home_text, "user": user})