
from typing import Dict, List
from fastapi import WebSocket

class ConnectionManager:
    def __init__(self):
        # Diccionario: program_id → lista de conexiones
        self.active_connections: Dict[int, List[WebSocket]] = {}

    async def connect(self, program_id: int, websocket: WebSocket):
        await websocket.accept()
        if program_id not in self.active_connections:
            self.active_connections[program_id] = []
        self.active_connections[program_id].append(websocket)

    def disconnect(self, program_id: int, websocket: WebSocket):
        if program_id in self.active_connections:
            self.active_connections[program_id].remove(websocket)
            if not self.active_connections[program_id]:
                del self.active_connections[program_id]

    async def broadcast(self, program_id: int, message: dict):
        if program_id in self.active_connections:
            for connection in self.active_connections[program_id]:
                await connection.send_json(message)
manager = ConnectionManager()



