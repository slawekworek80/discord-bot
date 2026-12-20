import discord
import os
import datetime
import random
import zoneinfo
from discord.ext import commands, tasks
from dotenv import load_dotenv

# Wczytanie zmiennych z pliku .env
load_dotenv()

# Pobranie tokenu ze zmiennej środowiskowej
TOKEN = os.getenv('DISCORD_TOKEN')

if not TOKEN:
    raise ValueError("Nie znaleziono tokenu w zmiennych środowiskowych! Sprawdź plik .env.")

# Konfiguracja strefy czasowej dla Polski
WARSAW_TZ = zoneinfo.ZoneInfo("Europe/Warsaw")

# Godziny wysyłania przypomnień
FRIDAY_NOTIF_TIME = datetime.time(hour=8, minute=0, second=0, tzinfo=WARSAW_TZ)   # W piątek o 08:00
SATURDAY_NOTIF_TIME = datetime.time(hour=7, minute=0, second=0, tzinfo=WARSAW_TZ) # W sobotę o 07:00

# Podmień ten numer na ID Twojego kanału tekstowego z Discorda (musi być liczbą, bez cudzysłowu)
CHANNEL_ID = 1560933963604688959

# Słownik dozwolonych ról: "komenda/nazwa wpisywana": "Dokładna nazwa roli na serwerze"
ROLE_MAP = {
    "grafik": "Grafik",
    "admin": "Admin",
    "programista": "Programista",
    "web-dev": "Web-Dev",
    "webdev": "Web-Dev",  # alternatywna pisownia dla wygody
    "marketing": "E-Marketing"
}

intents = discord.Intents.default()
intents.message_content = True
intents.members = True  # Wymagane do zarządzania członkami i sprawdzania ich ról

bot = commands.Bot(command_prefix="$", intents=intents)

# --- ZADANIA AUTOMATYCZNYCH PRZYPOMNIEŃ ---

@tasks.loop(time=FRIDAY_NOTIF_TIME)
async def friday_reminder():
    now = datetime.datetime.now(WARSAW_TZ)
    # 4 to Piątek w Pythonie
    if now.weekday() == 4:
        channel = bot.get_channel(CHANNEL_ID)
        if channel:
            embed = discord.Embed(
                title="🔔 Przypomnienie o zajęciach",
                description="Dzisiaj są zajęcia!",
                color=discord.Color.blue()
            )
            embed.add_field(name="⏰ Godzina rozpoczęcia:", value="**16:15**", inline=False)
            embed.set_footer(text="Powodzenia na zajęciach! Sprawdź swój plan komendą: $planpiatek")
            await channel.send(content="@everyone", embed=embed)

@tasks.loop(time=SATURDAY_NOTIF_TIME)
async def saturday_reminder():
    now = datetime.datetime.now(WARSAW_TZ)
    # 5 to Sobota w Pythonie
    if now.weekday() == 5:
        channel = bot.get_channel(CHANNEL_ID)
        if channel:
            embed = discord.Embed(
                title="🔔 Przypomnienie o zajęciach",
                description="Dzisiaj rano masz zajęcia!",
                color=discord.Color.gold()
            )
            embed.add_field(name="⏰ Godzina rozpoczęcia:", value="**08:15**", inline=False)
            embed.set_footer(text="Wstań i weź kawę oraz sprawdź swój plan pod komendą $plansobota!")
            await channel.send(content="@everyone", embed=embed)

@friday_reminder.before_loop
@saturday_reminder.before_loop
async def before_reminders():
    await bot.wait_until_ready()

# --- ZDARZENIA I KOMENDY BOTA ---

@bot.event
async def on_ready():
    print("Bot gotowy")
    # Uruchomienie pętli przypomnień po wystartowaniu bota
    if not friday_reminder.is_running():
        friday_reminder.start()
    if not saturday_reminder.is_running():
        saturday_reminder.start()

@bot.command()
async def pomoc(ctx):
    await ctx.send("""
        Dostępne komendy: ```$witaj, $czas, $pomoc, $planpiatek, $plansobota, $terminy, $rola <grafik|admin|programista|web-dev|marketing>```
    Bot w piątki i soboty wysyła powiadomienia przed rozpoczęciem zajęć.
    """)

@bot.command()
async def witaj(ctx):
    await ctx.send(f"Witaj {ctx.author.display_name}")  

@bot.command()
async def czas(ctx):
    time = datetime.datetime.now()
    await ctx.send(f"Jest godzina: {time.strftime('%H:%M')}")

@bot.command()
async def planpiatek(ctx):
    await ctx.send(file=discord.File("planpt.png"))

@bot.command()
async def plansobota(ctx):
    await ctx.send(file=discord.File("plansb.png"))

@bot.command()
async def terminy(ctx):
    await ctx.send("""Najblizsze terminy zaliczeniowe: 
         T0:  19 Luty, 20 Luty (2027)
         T1:  26 Luty, 27 Luty (2027)
    """)

@bot.command()
async def rola(ctx, *, nazwa_roli: str = None):
    if not nazwa_roli:
        dostepne = ", ".join(f"`{k}`" for k in ROLE_MAP.keys())
        await ctx.send(f"⚠️ Musisz podać nazwę roli! Dostępne role: {dostepne}\nPrzykład: `$rola grafik`")
        return

    nazwa_klejona = nazwa_roli.strip().lower()

    if nazwa_klejona not in ROLE_MAP:
        dostepne = ", ".join(f"`{k}`" for k in ROLE_MAP.keys())
        await ctx.send(f"❌ Nieznana rola. Wybierz jedną z: {dostepne}")
        return

    # Zbiór unikalnych nazw ról zarządzanych przez bota
    managed_role_names = set(ROLE_MAP.values())

    # Sprawdzenie, czy użytkownik ma już JAKĄKOLWIEK rolę z tej grupy
    user_existing_roles = [r for r in ctx.author.roles if r.name in managed_role_names]

    if user_existing_roles:
        posiadana = user_existing_roles[0].name
        await ctx.send(f"❌ {ctx.author.mention}, posiadasz już rolę z tej grupy (**{posiadana}**). Nie możesz dodać kolejnej!")
        return

    target_role_name = ROLE_MAP[nazwa_klejona]
    role = discord.utils.get(ctx.guild.roles, name=target_role_name)

    if not role:
        await ctx.send(f"⚠️ Rola **{target_role_name}** nie istnieje jeszcze na tym serwerze. Poproś administratora o jej utworzenie.")
        return

    try:
        await ctx.author.add_roles(role)
        await ctx.send(f"✅ {ctx.author.mention}, pomyślnie nadano rolę **{role.name}**!")
    except discord.Forbidden:
        await ctx.send("❌ Bot nie ma wystarczających uprawnień (Zarządzanie rolami) lub jego rola jest w hierarchii niżej niż rola, którą próbuje nadać.")

bot.run(TOKEN)