import discord
from discord.ext import commands
import asyncio

# --- ตั้งค่าตรงนี้ให้ถูกต้อง ---
TOKEN = 'MTQ4MTIxMzQ1NDg5MDE3MjUyOA.G_q4nX.TqbZRHOrdMknK0cqMDA6-wx17AQ7whSs7h0f7Y'
PUBLIC_CHANNEL_ID = 1469648168567181438  # ไอดีห้องที่จะส่งประกาศ
ADMIN_CHANNEL_ID = 1469643361223704662   # ไอดีห้องสั่งการ (หลังบ้าน)
# ------------------

intents = discord.Intents.default()
intents.message_content = True
bot = commands.Bot(command_prefix='!', intents=intents)

@bot.event
async def on_ready():
    print(f'✅ บอท {bot.user.name} ออนไลน์แล้ว!')

@bot.command()
async def announce(ctx, *, message: str = None):
    # 1. เช็คว่าพิมพ์ข้อความมาไหม
    if message is None:
        return await ctx.send("❌ กรุณาพิมพ์ข้อความหลังคำสั่งด้วยครับ เช่น: `!announce สวัสดีทุกคน`")

    # 2. เช็คว่าสั่งจากห้องหลังบ้านไหม
    if ctx.channel.id != ADMIN_CHANNEL_ID:
        return await ctx.send("⚠️ คำสั่งนี้ใช้ได้เฉพาะในห้องหลังบ้านเท่านั้น")

    try:
        target_channel = bot.get_channel(PUBLIC_CHANNEL_ID)
        
        if target_channel is None:
            return await ctx.send("❌ หาห้องประกาศไม่เจอ เช็ค ID ในโค้ดอีกทีครับ")

        # ส่งประกาศทันที (แบบง่ายที่สุด)
        await target_channel.send(message)
        await ctx.send(f"📢 ส่งประกาศไปที่ <#{PUBLIC_CHANNEL_ID}> เรียบร้อย!")

    except Exception as e:
        await ctx.send(f"❌ เกิดข้อผิดพลาด: {e}")

bot.run(TOKEN)
