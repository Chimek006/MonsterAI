# Monster IA przez ngrok na laptopie

Ten tryb odpala wszystko lokalnie przez Docker:

- frontend: http://localhost:5173
- backend API: http://localhost:8000
- MinIO: http://localhost:9001
- Mailpit: http://localhost:8025
- publiczny tunel ngrok do frontendu

Frontend wysyla requesty do `/api`, a Vite przekazuje je do backendu. Dzieki temu ten sam link ngrok dziala tez z telefonu i z innego miasta.

## 1. Wez darmowy token ngrok

1. Zaloz darmowe konto na https://ngrok.com
2. Wejdz w dashboard ngrok i skopiuj `Authtoken`.
3. W PowerShellu w folderze projektu ustaw token:

```powershell
$env:NGROK_AUTHTOKEN="TU_WKLEJ_TOKEN"
```

## 2. Odpal strone

W folderze:

```powershell
C:\Users\mateu\Desktop\Monster-AI
```

uruchom:

```powershell
docker compose -f compose.ngrok.yml up --build
```

Pierwsze odpalenie moze potrwac dlugo, bo Docker pobiera obrazy i zaleznosci.

## 3. Skad wziac link

Po starcie ngrok wypisze w logach adres HTTPS podobny do:

```text
https://example.ngrok-free.app
```

Mozesz tez wejsc lokalnie tutaj:

```text
http://localhost:4040
```

Tam ngrok pokazuje aktywny tunel. Wysylasz dziewczynie adres HTTPS z ngrok.

## 4. Zatrzymanie

W terminalu z dzialajacym compose nacisnij:

```text
Ctrl+C
```

Potem mozesz posprzatac kontenery:

```powershell
docker compose -f compose.ngrok.yml down
```

Dane bazy i MinIO zostaja w Docker volumes. Jesli kiedys chcesz wyzerowac baze i obrazki:

```powershell
docker compose -f compose.ngrok.yml down -v
```

## Wazne

- Laptop musi byc wlaczony, podlaczony do internetu i nie moze usnac.
- Nie wystawiaj panelu admina obcym osobom.
- Domyslny sekret JWT w `Monster-IA-Backend/.env` jest tylko lokalny/testowy.
- Jesli zmienisz frontend, Vite powinien odswiezyc go automatycznie.
- Jesli zmienisz backend, kontener moze sam przeladowac pliki tylko tam, gdzie uvicorn to wspiera. W razie problemu zrestartuj compose.
