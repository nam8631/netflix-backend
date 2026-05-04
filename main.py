from fastapi import FastAPI
from pydantic import BaseModel
import os

app = FastAPI(title="Netflix Backend API - Railway")

class NetflixRequest(BaseModel):
    action: str
    username: str = None
    password: str = None
    token: str = None
    telegram_user_id: int = None
    service: str = "netflix"

@app.get("/")
def root():
    return {"message": "Netflix Backend is running on Railway!"}

@app.post("/api/netflix")
async def netflix_handler(data: NetflixRequest):
    if data.action == "login":
        # TODO: Thay bằng logic login thật của bạn
        if data.username and data.password:
            # Giả sử login thành công → trả về token
            fake_token = "BgjXuOvcAxLCAShKZeixdSU2UbGckf5lNOMmITPGZUvxXINB2..."
            return {
                "success": True,
                "token": fake_token,
                "message": "Login thành công (demo)"
            }
        return {"success": False, "error": "Sai tài khoản hoặc mật khẩu"}

    elif data.action == "get_link":
        base = f"https://www.netflix.com/browse?nfltoken={data.token}"
        if data.telegram_user_id:
            base += f"&tg={data.telegram_user_id}"
        return {"success": True, "link": base}

    return {"success": False, "error": "Action không hợp lệ"}