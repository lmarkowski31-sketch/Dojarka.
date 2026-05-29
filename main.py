import discord
from discord.ext import commands
import asyncio
import random
import os

TOKEN = ("TOKEN")

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(
    command_prefix="!",
    intents=intents
)

running = {}

OSOBY = {

    "Lila": {
        "folder": "lila",

        "ulegla": [
            "hej 💕",
            "powoli...",
            "grzeczny jesteś"
        ],

        "dominujaca": [
            "masz słuchać.",
            "szybciej.",
            "dobry chłopak."
        ]
    },

    "Natsu": {
        "folder": "natsu",

        "ulegla": [
            "mmm 💕",
            "kochany"
        ],

        "dominujaca": [
            "grzecznie.",
            "ruszaj się."
        ]
    },

    "Suzan": {
        "folder": "suzan",

        "ulegla": [
            "hej 💕",
            "powolutku..."
        ],

        "dominujaca": [
            "słuchaj mnie.",
            "dalej."
        ]
    },

    "Wersow": {
        "folder": "wersow",

        "ulegla": [
            "hehe 💕",
            "dobrze ci idzie"
        ],

        "dominujaca": [
            "mocniej.",
            "dalej."
        ]
    },

    "Didka": {
        "folder": "didka",

        "ulegla": [
            "hej 💕",
            "spokojnie..."
        ],

        "dominujaca": [
            "nie przestawaj.",
            "szybciej."
        ]
    }
}

async def wysylanie(channel, osoba, tryb):

    running[channel.id] = True

    while running.get(channel.id):

        dane = osoby[osoba]

        tekst = random.choice(
            dane[tryb]
        )

        files = [
            f for f in os.listdir(
                dane["folder"]
            )
            if f.endswith(
                (".png", ".jpg", ".jpeg")
            )
        ]

        if not files:
            await channel.send(
                "Brak zdjęć."
            )
            return

        image = random.choice(files)

        path = os.path.join(
            dane["folder"],
            image
        )

        file = discord.File(
            path,
            filename="foto.jpg"
        )

        embed = discord.Embed(
            title=f"{osoba}",
            description=tekst,
            color=discord.Color.purple()
        )

        embed.set_image(
            url="attachment://foto.jpg"
        )

        await channel.send(
            embed=embed,
            file=file
        )

        await asyncio.sleep(10)

class Tryby(discord.ui.View):

    def __init__(self, osoba):
        super().__init__(timeout=None)
        self.osoba = osoba

    @discord.ui.button(
        label="Uległa 💕",
        style=discord.ButtonStyle.primary
    )
    async def ulegla(
        self,
        interaction: discord.Interaction,
        button: discord.ui.Button
    ):

        await interaction.response.send_message(
            f"Uruchomiono tryb uległa dla {self.osoba}"
        )

        bot.loop.create_task(
            wysylanie(
                interaction.channel,
                self.osoba,
                "ulegla"
            )
        )

    @discord.ui.button(
        label="Dominująca 🔥",
        style=discord.ButtonStyle.danger
    )
    async def dominujaca(
        self,
        interaction: discord.Interaction,
        button: discord.ui.Button
    ):

        await interaction.response.send_message(
            f"Uruchomiono tryb dominująca dla {self.osoba}"
        )

        bot.loop.create_task(
            wysylanie(
                interaction.channel,
                self.osoba,
                "dominujaca"
            )
        )

class WyborOsoby(discord.ui.View):

    async def pokaz_osobe(
        self,
        interaction,
        osoba
    ):

        dane = osoby[osoba]

        files = [
            f for f in os.listdir(
                dane["folder"]
            )
            if f.endswith(
                (".png", ".jpg", ".jpeg")
            )
        ]

        if not files:

            await interaction.response.send_message(
                "Brak zdjęć."
            )

            return

        image = random.choice(files)

        path = os.path.join(
            dane["folder"],
            image
        )

        file = discord.File(
            path,
            filename="foto.jpg"
        )

        embed = discord.Embed(
            title=f"Cześć tu {osoba} 💕",
            description="Wybierz tryb poniżej.",
            color=discord.Color.purple()
        )

        embed.set_image(
            url="attachment://foto.jpg"
        )

        await interaction.response.send_message(
            embed=embed,
            file=file,
            view=Tryby(osoba)
        )

    @discord.ui.button(
        label="Lila",
        style=discord.ButtonStyle.success
    )
    async def lila(
        self,
        interaction,
        button
    ):

        await self.pokaz_osobe(
            interaction,
            "Lila"
        )

    @discord.ui.button(
        label="Natsu",
        style=discord.ButtonStyle.secondary
    )
    async def natsu(
        self,
        interaction,
        button
    ):

        await self.pokaz_osobe(
            interaction,
            "Natsu"
        )

    @discord.ui.button(
        label="Suzan",
        style=discord.ButtonStyle.primary
    )
    async def suzan(
        self,
        interaction,
        button
    ):

        await self.pokaz_osobe(
            interaction,
            "Suzan"
        )

    @discord.ui.button(
        label="Wersow",
        style=discord.ButtonStyle.danger
    )
    async def wersow(
        self,
        interaction,
        button
    ):

        await self.pokaz_osobe(
            interaction,
            "Wersow"
        )

    @discord.ui.button(
        label="Didka",
        style=discord.ButtonStyle.success
    )
    async def didka(
        self,
        interaction,
        button
    ):

        await self.pokaz_osobe(
            interaction,
            "Didka"
        )

@bot.event
async def on_ready():

    print(
        f"Zalogowano jako {bot.user}"
    )

    await bot.tree.sync()

@bot.tree.command(
    name="dojenie",
    description="Start"
)
async def dojenie(
    interaction: discord.Interaction
):

    await interaction.response.send_message(
        "Wybierz osobę 👇",
        view=WyborOsoby()
    )

@bot.tree.command(
    name="stop",
    description="Stop"
)
async def stop(
    interaction: discord.Interaction
):

    running[interaction.channel.id] = False

    await interaction.response.send_message(
        "Zatrzymano."
    )

bot.run(TOKEN)