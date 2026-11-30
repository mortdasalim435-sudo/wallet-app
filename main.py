from kivy.lang import Builder
from kivy.app import App
from kivy.uix.screenmanager import ScreenManager, Screen
from kivy.properties import StringProperty
import requests

Builder.load_file("screens.kv")

API_URL = "http://127.0.0.1:5000"


class LoginScreen(Screen):
    error_message = StringProperty("")

    def login(self, phone, password):
        if not phone or not password:
            self.error_message = "الرجاء تعبئة جميع الحقول"
            return
        try:
            response = requests.post(f"{API_URL}/auth/login", json={
                "phone": phone,
                "password": password
            }, timeout=5)
            if response.status_code == 200:
                data = response.json()
                App.get_running_app().auth_token = data.get("token")
                self.error_message = ""
                self.manager.current = "home"
            else:
                self.error_message = response.json().get("error", "فشل تسجيل الدخول")
        except requests.exceptions.ConnectionError:
            self.error_message = "تعذر الاتصال بالسيرفر"


class RegisterScreen(Screen):
    error_message = StringProperty("")
    success_message = StringProperty("")

    def register(self, phone, password, full_name):
        if not phone or not password or not full_name:
            self.error_message = "الرجاء تعبئة جميع الحقول"
            return
        try:
            response = requests.post(f"{API_URL}/auth/register", json={
                "phone": phone,
                "password": password,
                "full_name": full_name
            }, timeout=5)
            if response.status_code == 201:
                self.error_message = ""
                self.success_message = "تم إنشاء الحساب، سجل دخولك الآن"
                self.manager.current = "login"
            else:
                self.error_message = response.json().get("error", "فشل إنشاء الحساب")
        except requests.exceptions.ConnectionError:
            self.error_message = "تعذر الاتصال بالسيرفر"


class HomeScreen(Screen):
    pass


class WalletApp(App):
    auth_token = StringProperty("")

    def build(self):
        sm = ScreenManager()
        sm.add_widget(LoginScreen(name="login"))
        sm.add_widget(RegisterScreen(name="register"))
        sm.add_widget(HomeScreen(name="home"))
        return sm


if __name__ == "__main__":
    WalletApp().run()
