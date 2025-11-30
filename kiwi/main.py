import threading
import requests
from kivy.app import App
from kivy.lang import Builder
from kivy.uix.boxlayout import BoxLayout
from kivy.clock import mainthread

KV = """
<ChatBox>:
    orientation: "vertical"
    padding: 10
    spacing: 10

    ScrollView:
        id: scroll
        do_scroll_x: False
        do_scroll_y: True

        GridLayout:
            id: chat_list
            cols: 1
            size_hint_y: None
            height: self.minimum_height
            spacing: 12

    BoxLayout:
        size_hint_y: None
        height: "55dp"
        spacing: 10

        TextInput:
            id: user_input
            hint_text: "Ask something..."
            multiline: False
            on_text_validate: root.send_message()

        Button:
            text: "Send"
            size_hint_x: None
            width: "80dp"
            on_release: root.send_message()
"""

class ChatBox(BoxLayout):
    API_URL = "http://192.168.1.7:8000/chat"   # ← your backend API

    @mainthread
    def add_message(self, text, sender="bot"):
        from kivy.uix.label import Label

        bubble_color = (1, 1, 1, 1) if sender == "user" else (.90, .90, .90, 1)
        text_color = (0, 0, 0, 1)

        lbl = Label(
            text=f"[b]{sender.capitalize()}:[/b] {text}",
            size_hint_y=None,
            height=0,
            markup=True,
            padding=(10, 10),
            color=text_color,
            halign="left",
            valign="middle",
        )
        lbl.text_size = (self.width * 0.9, None)
        lbl.bind(
            texture_size=lambda instance, value: setattr(instance, "height", value[1] + 20)
        )

        self.ids.chat_list.add_widget(lbl)
        self.ids.scroll.scroll_y = 0

    def send_message(self):
        msg = self.ids.user_input.text.strip()
        if not msg:
            return

        self.add_message(msg, sender="user")
        self.ids.user_input.text = ""

        threading.Thread(target=self._send_request, args=(msg,), daemon=True).start()

    def _send_request(self, text):
        try:
            resp = requests.post(self.API_URL, json={"query": text}, timeout=15)
            if resp.status_code == 200:
                reply = resp.json().get("response", "No response.")
            else:
                reply = f"Server error: {resp.status_code}"
        except Exception as e:
            reply = f"Network error: {e}"

        self.add_message(reply, sender="bot")


class ChatApp(App):
    def build(self):
        return Builder.load_string(KV)


if __name__ == "__main__":
    ChatApp().run()
