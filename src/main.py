import flet as ft
import requests, datetime

API_KEY = "AQ.Ab8RN6LP8J7Q66mcmXrOY5iO5hgNh0erm-cbK1YLLO4XOr8w4w"

def main(page: ft.Page):
    page.title = "JARVIS"
    page.theme_mode = ft.ThemeMode.DARK
    chat = ft.ListView(expand=True, auto_scroll=True, spacing=10)
    inp = ft.TextField(hint_text="Ketik / tanya apa aja...", expand=True)
    status = ft.Text("JARVIS Online - Siap Bos", color="green")

    def kirim(e=None):
        teks = inp.value.strip()
        if not teks: return
        chat.controls.append(ft.Text(f"Kamu: {teks}", color="white"))
        inp.value = ""
        page.update()
        chat.controls.append(ft.Text("JARVIS: Lagi mikir...", color="yellow"))
        page.update()
        try:
            url = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-1.5-flash:generateContent?key={API_KEY}"
            data = {"contents": [{"parts": [{"text": f"Kamu Jarvis, asisten gaul Indonesia, jawab singkat max 3 kalimat. Pertanyaan: {teks}"}]}]}
            r = requests.post(url, json=data, timeout=25)
            jawab = r.json()['candidates'][0]['content']['parts'][0]['text']
        except:
            jawab = "Waduh, otak saya error. Cek API Key / internet."
        chat.controls.pop()
        chat.controls.append(ft.Text(f"JARVIS: {jawab}", color="cyan"))
        page.update()

    page.add(
        ft.Text("J A R V I S", size=30, weight="bold", color="cyan"),
        status,
        chat,
        ft.Row([inp, ft.ElevatedButton("Kirim", on_click=kirim)]),
        ft.Row([
            ft.ElevatedButton("Jam", on_click=lambda e: chat.controls.append(ft.Text(f"JARVIS: Sekarang jam {datetime.datetime.now().strftime('%H:%M')}"))),
            ft.ElevatedButton("YouTube", on_click=lambda e: page.launch_url("https://youtube.com")),
        ])
    )
    inp.on_submit = kirim

ft.app(target=main)
