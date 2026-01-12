from kivy.app import App
from kivy.lang import Builder
from kivy.uix.boxlayout import BoxLayout


class EnviroAlertLayout(BoxLayout):
    pass


class EnviroAlertApp(App):

    def build(self):
        self.title = "EnviroAlert"
        return Builder.load_file("enviroalert.kv")

    def send_alert(self):
        # Read inputs from the UI
        disaster = self.root.ids.disaster.text
        location = self.root.ids.location.text
        severity = self.root.ids.severity.text

        # Simple validation
        if disaster == "Select Disaster Type":
            self.root.ids.status.text = "⚠️ Please select a disaster type"
            return

        if location.strip() == "":
            self.root.ids.status.text = "⚠️ Please enter a location"
            return

        if severity.strip() == "":
            self.root.ids.status.text = "⚠️ Please enter severity level"
            return

        # Simulation result (no real server)
        self.root.ids.status.text = (
            "✅ ALERT SENT SUCCESSFULLY\n\n"
            f"Disaster: {disaster}\n"
            f"Location: {location}\n"
            f"Severity: {severity}"
        )


if __name__ == "__main__":
    EnviroAlertApp().run()
