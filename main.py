from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button
from kivy.clock import Clock
import threading
import os


class DownloaderScreen(BoxLayout):
    def __init__(self, **kwargs):
        super().__init__(orientation="vertical", padding=20, spacing=15, **kwargs)
        self.add_widget(Label(text="FAYYAXO", font_size=40, bold=True))
        self.add_widget(Label(text="Social Media Downloader", font_size=22))
        self.link_box = TextInput(
            hint_text="Yahan video ka link paste karo",
            multiline=False,
            size_hint_y=None,
            height=60,
        )
        self.add_widget(self.link_box)
        self.status = Label(text="Link paste karke Download dabao")
        self.add_widget(self.status)
        btn = Button(text="DOWNLOAD", size_hint_y=None, height=70)
        btn.bind(on_press=self.on_download)
        self.add_widget(btn)

    def set_status(self, text):
        Clock.schedule_once(lambda dt: setattr(self.status, "text", text))

    def download_folder(self):
        # Android par app ke liye mehfooz jagah; PC par test ho to Downloads.
        try:
            from android.storage import primary_external_storage_path

            base = primary_external_storage_path()
            return os.path.join(base, "Download", "FAYYAXO")
        except Exception:
            return os.path.join(os.path.expanduser("~"), "Downloads", "FAYYAXO")

    def on_download(self, instance):
        link = self.link_box.text.strip()
        if not link:
            self.status.text = "Pehle link paste karo!"
            return
        self.status.text = "Download ho raha hai, intezar karo..."
        threading.Thread(target=self.download_video, args=(link,), daemon=True).start()

    def download_video(self, link):
        try:
            import yt_dlp

            folder = self.download_folder()
            os.makedirs(folder, exist_ok=True)
            options = {"outtmpl": folder + "/%(title)s.%(ext)s", "quiet": True}
            with yt_dlp.YoutubeDL(options) as ydl:
                ydl.download([link])
            self.set_status("Download ho gaya! Download/FAYYAXO folder dekho")
        except Exception:
            self.set_status("Masla aya, link check karke dobara try karo")


class FayyaxoApp(App):
    def build(self):
        return DownloaderScreen()


if __name__ == "__main__":
    FayyaxoApp().run()
