import json, os, asyncio
from random import randint

import discord
from discord.ext import commands

DATA_FILE = "./xp_data.json"
COUNTDOWN = 30

def load_xp():
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, "r") as file:
            return json.load(file)
    else:
        return {}
    
def save_xp(data: dict):
    with open(DATA_FILE, "w") as file:
        json.dump(data, file)


class XPSystem(commands.Cog):
    def __init__(self, bot: commands.Bot):
        super().__init__()
        self.bot = bot
        self.xp_data = load_xp()
        self.cooldown = {}
        
    def add_xp(self, user_id: int, amount: int) -> int:
        user_id = str(user_id)
        
        current_xp = self.xp_data.get(user_id, 0)
        current_xp += amount
        self.xp_data[user_id] = current_xp
        save_xp(self.xp_data)
        
        return current_xp
    
    @commands.Cog.listener()
    async def on_message(self, message: discord.Message):
        if message.author.bot:
            return
        
        user_id = message.author.id
        time_now = asyncio.get_event_loop().time()
        
        if user_id in self.cooldown and time_now - self.cooldown[user_id] < COUNTDOWN:
            return
            
        
        self.cooldown[user_id] = time_now
        
        gained = randint(5, 15)
        new_xp = self.add_xp(user_id=user_id, amount=gained)
    
    @commands.command(name="xp")
    async def check_own_xp(self, ctx: commands.Context):
        user_id = str(ctx.author.id)
        xp = self.xp_data.get(user_id, 0)
        level = xp // 100
        
        embed = discord.Embed(
            title=f"{ctx.author.display_name}'s XP Stats",
            color=discord.Color.blurple()
        )
        
        embed.add_field(name="XP", value=f"{xp}", inline=True)
        embed.add_field(name="Level", value=f"{level}", inline=True)
        
        return await ctx.send(embed=embed)
    
    @commands.command(name="xpof")
    async def check_someones_xp(self, ctx: commands.Context, user: discord.User):
        user_id = str(user.id)
        xp = self.xp_data.get(user_id, 0)
        level = xp // 100
        
        embed = discord.Embed(
            title=f"{user.display_name}'s XP Stats",
            color=discord.Color.blurple()
        )
        
        embed.add_field(name="XP", value=f"{xp}", inline=True)
        embed.add_field(name="Level", value=f"{level}", inline=True)
        
        return await ctx.send(embed=embed)
    
    @commands.command(name="leaderboard")
    async def leaderboard(self, ctx: commands.Context):
        if not self.xp_data:
            return await ctx.send("No XP Data Available Yet!")
        
        sorted_users = sorted(self.xp_data.items(), key=lambda x: x[1], reverse=True)
        top_users = sorted_users[:5]
        
        embed = discord.Embed(
            title="Top 5 Leaderboard",
            color=discord.Color.yellow()
        )
        
        for i, (user_id, xp) in enumerate(top_users, start=1):
            user: discord.User = self.bot.get_user(int(user_id))
            name = user.name
            level = xp // 100
            
            embed.add_field(
                name=f"#{i} {name}",
                value=f"**XP:** {xp} | **Level:** {level}",
                inline=False
            )
            
        return await ctx.send(embed=embed)
        
        
        
async def setup(bot: commands.Bot):
    await bot.add_cog(XPSystem(bot=bot))