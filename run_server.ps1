#!/usr/bin/env powershell
# Script para iniciar el servidor Django de TechShop
# Uso: .\run_server.ps1

Write-Host "==================================================" -ForegroundColor Cyan
Write-Host "     TechShop - Django E-commerce" -ForegroundColor Cyan
Write-Host "==================================================" -ForegroundColor Cyan
Write-Host ""

# Activar el entorno virtual
Write-Host "Activando entorno virtual..." -ForegroundColor Yellow
& .\venv\Scripts\Activate.ps1

# Iniciar el servidor
Write-Host ""
Write-Host "Iniciando servidor Django..." -ForegroundColor Green
Write-Host "Abre http://127.0.0.1:8000/ en tu navegador" -ForegroundColor Green
Write-Host ""
Write-Host "Credenciales admin:" -ForegroundColor Yellow
Write-Host "  Usuario: admin" -ForegroundColor White
Write-Host "  Contraseña: admin123" -ForegroundColor White
Write-Host ""
Write-Host "Para detener el servidor, presiona Ctrl+C" -ForegroundColor Yellow
Write-Host ""

python manage.py runserver
