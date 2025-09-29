from fastapi import FastAPI, WebSocket, WebSocketDisconnect
from fastapi.responses import FileResponse
from pynput.mouse import Controller as MouseController, Button
from pynput.keyboard import Controller as KeyboardController, Key
import json

app = FastAPI()
mouse = MouseController()
keyboard = KeyboardController()

# 键位映射表
KEY_MAPPING = {
    'Escape': Key.esc,
    'F1': Key.f1, 'F2': Key.f2, 'F3': Key.f3, 'F4': Key.f4,
    'F5': Key.f5, 'F6': Key.f6, 'F7': Key.f7, 'F8': Key.f8,
    'F9': Key.f9, 'F10': Key.f10, 'F11': Key.f11, 'F12': Key.f12,
    'Tab': Key.tab,
    'CapsLock': Key.caps_lock,
    'ShiftLeft': Key.shift_l,
    'ShiftRight': Key.shift_r,
    'ControlLeft': Key.ctrl_l,
    'ControlRight': Key.ctrl_r,
    'AltLeft': Key.alt_l,
    'AltRight': Key.alt_r,
    'MetaLeft': Key.cmd_l,
    'MetaRight': Key.cmd_r,
    'Enter': Key.enter,
    'Backspace': Key.backspace,
    'Delete': Key.delete,
    'ArrowUp': Key.up,
    'ArrowDown': Key.down,
    'ArrowLeft': Key.left,
    'ArrowRight': Key.right,
    ' ': Key.space,
}

@app.get("/")
async def index():
    return FileResponse('index.html')

@app.websocket("/ws")
async def ws_endpoint(ws: WebSocket):
    await ws.accept()
    try:
        while True:
            msg = await ws.receive_text()
            data = json.loads(msg)
            
            if data["type"] == "move":
                # 鼠标移动
                dx, dy = data["dx"], data["dy"]
                mouse.move(dx, dy)
                
            elif data["type"] == "click":
                # 鼠标点击
                btn = data["button"]
                if btn == "left":
                    mouse.click(Button.left, 1)
                elif btn == "right":
                    mouse.click(Button.right, 1)
                elif btn == "middle":
                    mouse.click(Button.middle, 1)
                    
            elif data["type"] == "keydown":
                # 按键按下
                key = data["key"]
                if key in KEY_MAPPING:
                    keyboard.press(KEY_MAPPING[key])
                else:
                    # 处理普通字符键
                    try:
                        keyboard.press(key)
                    except ValueError:
                        pass
                        
            elif data["type"] == "keyup":
                # 按键释放
                key = data["key"]
                if key in KEY_MAPPING:
                    keyboard.release(KEY_MAPPING[key])
                else:
                    # 处理普通字符键
                    try:
                        keyboard.release(key)
                    except ValueError:
                        pass
                        
    except WebSocketDisconnect:
        pass

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)