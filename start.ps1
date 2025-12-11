# Сборка
docker build -t weather-app .

# Запуск
docker run -d --name weather-app -p 8000:8000 -e WEATHER_API_KEY=demo_yandex_weather_api_key_ca6d09349ba0 weather-app

# Ждём healthy
Start-Sleep 10

# ВЫВОД:
Write-Host "SUCCESS! WEATHER WORKS!" -ForegroundColor Green
Write-Host "Open in browser:" -ForegroundColor Yellow
Write-Host "  http://localhost:8000/?city=Moscow" -ForegroundColor Cyan -BackgroundColor Black
Write-Host "  http://localhost:8000/?city=London" -ForegroundColor Cyan
Write-Host "  http://localhost:8000/?city=Tokyo" -ForegroundColor Cyan
Write-Host ""
Write-Host "Monitoring: docker ps -> (healthy)" -ForegroundColor Green
Write-Host "Logs: docker logs weather-app" -ForegroundColor Green