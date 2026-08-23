from app.repositories.user import UserDB
from app.core.security import hash_password, verify_password

async def register(username, email, phone, language, password, session):
    userdb = UserDB(session)
    search_user_username = await userdb.db_search_user_username(username)
    if search_user_username is not None:
        return "This username is busy"

    search_user_email = await userdb.db_search_user_email(email)

    if search_user_email is not None:
        return "This email is busy"

    hashed_password = hash_password(password)

    user_register = await userdb.db_register(username, email, phone, language, hashed_password)

    return user_register


async def login(email, password, session):
    userdb = UserDB(session)

    user_login = await userdb.db_login(email)

    if user_login is None:
        return "Email isn`t correct"

    verify = verify_password(password, user_login.password)
    if not verify:
        return "Password isn`t correct"

    return user_login


async def edit(user_id: int, username: str | None, language: str | None, session):
    edit_profil = await UserDB(session).db_edit_profil(user_id, username, language)
    return edit_profil