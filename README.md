# 🤖 discord-bot

Bot na Discorda dla grupy studentów. Przypomina o zajęciach, pokazuje plan i terminy zaliczeń oraz nadaje role.

## ✨ Funkcje

- 🔔 **Przypomnienia o zajęciach** z oznaczeniem `@everyone` (czas polski, `Europe/Warsaw`):
  - piątek o 08:00 (zajęcia od 16:15),
  - sobota o 07:00 (zajęcia od 08:15).
- 🗓️ **Plan zajęć** wysyłany jako obrazek.
- 📌 **Terminy zaliczeń** pod jedną komendą.
- 🎭 **Samodzielne wybieranie roli**, jednej z obsługiwanej grupy.

## 💬 Komendy

| Komenda | Opis |
|---|---|
| `$pomoc` | Lista komend |
| `$witaj` | Przywitanie |
| `$czas` | Aktualna godzina (według zegara serwera, na którym działa bot) |
| `$planpiatek` | Plan na piątek |
| `$plansobota` | Plan na sobotę |
| `$terminy` | Terminy zaliczeń |
| `$rola <nazwa>` | Nadanie roli |

Dostępne role: `grafik`, `admin`, `programista`, `web-dev` (lub `webdev`), `marketing`.

## 🚀 Uruchomienie

### Wymagania

- Python 3.9 lub nowszy
- Aplikacja bota utworzona w [Discord Developer Portal](https://discord.com/developers/applications)

### 1. Pobierz projekt

```bash
git clone https://github.com/slawekworek80/discord-bot.git
cd discord-bot
```

### 2. Zainstaluj zależności

```bash
python -m venv .venv
source .venv/bin/activate      # Windows: .venv\Scripts\activate
pip install discord.py python-dotenv tzdata
```

### 3. Skonfiguruj bota

Utwórz plik `.env` w katalogu projektu (nie dodawaj go do repozytorium):

```env
DISCORD_TOKEN=twoj_token
```

W Developer Portal, w zakładce **Bot**, włącz:

- **Server Members Intent**
- **Message Content Intent**

W pliku `main.py` ustaw `CHANNEL_ID` na ID kanału, na który mają trafiać przypomnienia.

### 4. Dodaj pliki z planem

Umieść w katalogu projektu:

- `planpt.png` (piątek)
- `plansb.png` (sobota)

### 5. Przygotuj serwer

- Utwórz role: `Grafik`, `Admin`, `Programista`, `Web-Dev`, `E-Marketing`.
- Nadaj botowi uprawnienia do czytania i wysyłania wiadomości, załączania plików, osadzania linków, wzmianki `@everyone` i zarządzania rolami.
- Ustaw rolę bota **wyżej** niż role, które ma nadawać.

### 6. Uruchom

```bash
python main.py
```

Po poprawnym starcie w konsoli pojawi się `Bot gotowy`.
