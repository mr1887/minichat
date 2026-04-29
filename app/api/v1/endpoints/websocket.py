import json
from fastapi import APIRouter, WebSocket, WebSocketDisconnect
from app.services.connection_manager import manager

router = APIRouter()

@router.websocket("/chat/{client_id}")
async def websocket_endpoint(websocket: WebSocket, client_id: str):
    # Kiểm tra session 
    session_id = websocket.cookies.get("session_id")
    if not session_id:
        await websocket.close(code=4001)
        return

    # Đăng ký kết nối vào manager
    await manager.connect(client_id, websocket)
    
    try:
        while True:
            # Nhận dữ liệu dưới dạng JSON: {"receiver_id": "user2", "message": "Hello!"}
            data = await websocket.receive_text()
            message_data = json.loads(data)
            
            receiver_id = message_data.get("receiver_id")
            content = message_data.get("message")

            # Gửi tới người nhận 
            await manager.send_personal_message(
                f"Từ {client_id}: {content}", 
                receiver_id
            )
            
    except WebSocketDisconnect:
        manager.disconnect(client_id)
    except Exception:
        manager.disconnect(client_id)