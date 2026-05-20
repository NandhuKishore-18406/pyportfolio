from textual.app import App, ComposeResult
from textual import events
from textual.widgets import Label, Button
import sys
class newapp(App[str]):
    def compose(self) -> ComposeResult:
        yield Label("Exit?")
        yield Button("yes",id="yes",variant="success")
        yield Button("no",id="no",variant="error")
    def on_button_pressed(self,event:Button.Pressed) -> None:
        self.exit(event.button.id)

if __name__ == "__main__":
    app = newapp()
    reply = app.run()
    print(f"you choose {reply}")
    if reply == "yes":
        sys.exit(0)
    else:      
        sys.exit(1)
