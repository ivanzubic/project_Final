from email.mime import text

import pyttsx3
from kivy.app import App
from kivy.uix.widget import Widget
from kivy.core.window import Window
from kivy.lang import Builder
import threading


Window.size = (700, 700)

engine = pyttsx3.init()

Builder.load_file("calc_dis.kv")

class MyLayout(Widget):
    def clear(self):
        text = self.ids.calc_input.text
        self.ids.calc_input.text = text[:-1] if len(text) > 1 else "0"

    def clear_all(self):
        self.ids.calc_input.text = "0"

    def divide(self):
        self.button_press("/")

    def multiply(self):
        self.button_press("*")

    def percent(self):
        self.button_press("%")

    def minus(self):
        self.button_press("-")

    def decimal(self):
        self.button_press(".")

    def plus(self):
        self.button_press("+")

    def speak(self, button):
        threading.Thread(
        target=self._speak_thread,
        args=(button,),
        daemon=True
    ).start()
        
    def _speak_thread(self, text):
        engine.stop()
        engine.say(str(text))
        engine.runAndWait()

    def equals(self):
        try:
            result = eval(self.ids.calc_input.text)
            self.ids.calc_input.text = str(result)
        except:
            self.ids.calc_input.text = "Error"
    def button_press(self, button):
        
        primary_text = self.ids.calc_input.text
        if primary_text == "0":
            self.ids.calc_input.text = ""
            self.ids.calc_input.text = f"{button}"
        else:
            self.ids.calc_input.text = f"{primary_text}{button}"

class KalkulatorApp(App):
    def build(self):
        return MyLayout()
    

if __name__ == "__main__":
    KalkulatorApp().run()
