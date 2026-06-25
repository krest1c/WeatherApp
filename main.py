import flet as ft
import requests

def main(page: ft.Page):
    page.title = "Weather-App"
    page.theme_mode = "dark"
    page.vertical_alignment = ft.MainAxisAlignment.CENTER
    
    city_input = ft.TextField(label="Введите город", width=400)
    weather_output = ft.Text("", size=16, selectable=True)
    loading = ft.ProgressRing(visible=False)
    
    def get_info(e):
        city = city_input.value.strip()
        
        if len(city) < 2 or len(city) > 20:
            weather_output.value = "❌ Введите корректное название города (2-20 символов)"
            weather_output.color = ft.Colors.RED
            page.update()
            return
        
        loading.visible = True
        weather_output.value = "⏳ Загрузка..."
        weather_output.color = ft.Colors.YELLOW
        page.update()
        
        API_KEY = "" #API-ключ с сайта
        URL = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric&lang=ru" #API-запрос: в данном приложении с сайта OpenWeatherMap, URL-запросы могут отличаться.
        
        try:
            res = requests.get(URL, timeout=15)
            
            if res.status_code == 200:
                data = res.json()
                
                temp = data['main']['temp']
                feels_like = data['main']['feels_like']
                temp_min = data['main']['temp_min']
                temp_max = data['main']['temp_max']
                description = data['weather'][0]['description']
                humidity = data['main']['humidity']
                wind_speed = data['wind']['speed']
                pressure = data['main']['pressure']
                
                weather_output.value = (
                    f"🏙️ Город: {data['name']}\n"
                    f"{'='*30}\n"
                    f"🌡️ Температура: {temp:.1f}°C\n"
                    f"🤔 Ощущается как: {feels_like:.1f}°C\n"
                    f"📊 Мин./Макс.: {temp_min:.1f}°C / {temp_max:.1f}°C\n"
                    f"🌤️ Погода: {description.capitalize()}\n"
                    f"💧 Влажность: {humidity}%\n"
                    f"💨 Ветер: {wind_speed:.1f} м/с\n"
                    f"📈 Давление: {pressure} гПа"
                )
                weather_output.color = ft.Colors.GREEN
                
            elif res.status_code == 404:
                weather_output.value = f"❌ Город '{city}' не найден\nПроверьте правильность написания"
                weather_output.color = ft.Colors.RED
                
            elif res.status_code == 401:
                weather_output.value = "❌ Ошибка API ключа. Проверьте ключ доступа"
                weather_output.color = ft.Colors.RED
                
            else:
                weather_output.value = f"❌ Ошибка сервера: {res.status_code}"
                weather_output.color = ft.Colors.RED
                
        except requests.exceptions.Timeout:
            weather_output.value = "⏰ Превышено время ожидания\nПроверьте интернет-соединение"
            weather_output.color = ft.Colors.RED
            
        except requests.exceptions.ConnectionError:
            weather_output.value = "🔌 Нет подключения к интернету\nПроверьте соединение"
            weather_output.color = ft.Colors.RED
            
        except Exception as err:
            weather_output.value = f"❌ Неизвестная ошибка:\n{str(err)}"
            weather_output.color = ft.Colors.RED
            
        finally:
            loading.visible = False
            page.update()
    
    def change_theme(e):
        current_theme = page.theme_mode
        page.theme_mode = "light" if current_theme == "dark" else "dark"
        if weather_output.value and "❌" not in weather_output.value:
            weather_output.color = ft.Colors.WHITE if page.theme_mode == "dark" else ft.Colors.BLACK
        page.update()
    
    def clear_input(e):
        city_input.value = ""
        weather_output.value = ""
        page.update()
    
    page.add(
        ft.Row(
            [
                ft.IconButton(ft.Icons.SUNNY, on_click=change_theme, tooltip="Сменить тему"),
                ft.Text("Программа для просмотра погоды", size=20, weight=ft.FontWeight.BOLD)
            ], 
            alignment=ft.MainAxisAlignment.CENTER
        ),
        ft.Divider(height=10),
        ft.Row([city_input], alignment=ft.MainAxisAlignment.CENTER),
        ft.Row(
            [
                ft.Button(
                    content=ft.Row(
                        [
                            ft.Icon(ft.Icons.SEARCH),
                            ft.Text("Получить погоду")
                        ],
                        alignment=ft.MainAxisAlignment.CENTER
                    ),
                    on_click=get_info,
                    style=ft.ButtonStyle(
                        bgcolor=ft.Colors.BLUE_600,
                        color=ft.Colors.WHITE,
                        elevation=5
                    )
                ),
                ft.Button(
                    content=ft.Text("Очистить"),
                    on_click=clear_input,
                    style=ft.ButtonStyle(
                        bgcolor=ft.Colors.GREY_600,
                        color=ft.Colors.WHITE,
                        elevation=3
                    )
                )
            ],
            alignment=ft.MainAxisAlignment.CENTER,
            spacing=10
        ),
        ft.Row([loading], alignment=ft.MainAxisAlignment.CENTER),
        ft.Divider(height=10),
        ft.Row([weather_output], alignment=ft.MainAxisAlignment.CENTER),
    )

ft.app(target=main)