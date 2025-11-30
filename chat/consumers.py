import json
from channels.generic.websocket import AsyncWebsocketConsumer


class ChatConsumer(AsyncWebsocketConsumer):
    async def connect(self):
        self.room_group_name = "chat_room"
        await self.channel_layer.group_add(self.room_group_name, self.channel_name)
        await self.accept()

        user = self.scope.get("user")
        username = user.username if getattr(user, "is_authenticated", False) else "匿名"
        await self.send(text_data=json.dumps({"message": f"✅ 连接成功！当前用户：{username}"}))

    async def disconnect(self, close_code):
        await self.channel_layer.group_discard(self.room_group_name, self.channel_name)

    async def receive(self, text_data=None, bytes_data=None):
        try:
            data = json.loads(text_data or "{}")
        except json.JSONDecodeError:
            data = {"message": str(text_data)}

        message = data.get("message", "")
        user = self.scope.get("user")
        username = user.username if getattr(user, "is_authenticated", False) else "匿名"
        formatted = f"[{username}]: {message}"

        await self.channel_layer.group_send(
            self.room_group_name,
            {"type": "chat.message", "message": formatted},
        )

    async def chat_message(self, event):
        await self.send(text_data=json.dumps({"message": event["message"]}))