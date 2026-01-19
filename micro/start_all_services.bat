@echo off
echo ===================================
echo Starting Microservices Architecture
echo ===================================
echo.

echo Starting Customer Service (port 8002)...
start "Customer Service" cmd /k "cd /d c:\assignment_01\micro\customer-service && python manage.py runserver 8002"
timeout /t 2 /nobreak > nul

echo Starting Book Service (port 8003)...
start "Book Service" cmd /k "cd /d c:\assignment_01\micro\book-service && python manage.py runserver 8003"
timeout /t 2 /nobreak > nul

echo Starting Cart Service (port 8004)...
start "Cart Service" cmd /k "cd /d c:\assignment_01\micro\cart-service && python manage.py runserver 8004"
timeout /t 2 /nobreak > nul

echo Starting Gateway (port 8005)...
start "Gateway" cmd /k "cd /d c:\assignment_01\micro\gateway && python manage.py runserver 8005"

echo.
echo ===================================
echo All services started!
echo ===================================
echo.
echo Customer Service: http://localhost:8002/api/customers/
echo Book Service:     http://localhost:8003/api/books/
echo Cart Service:     http://localhost:8004/api/carts/
echo Gateway Web:      http://localhost:8005/
echo.
echo Press any key to exit...
pause > nul
