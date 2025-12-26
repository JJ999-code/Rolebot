import discord
from discord.ext import commands

TOKEN_FILE = "token.txt"
ALLOWED_CHANNEL_NAME = "bitching-only"
MIN_REQUIRED_ROLE_NAME = "Responsible Administrator"

intents = discord.Intents.default()
intents.message_content = True
intents.members = True

bot = commands.Bot(
    command_prefix=".",
    intents=intents,
    case_insensitive=True
)


def in_allowed_channel():
    async def predicate(ctx: commands.Context):
        return ctx.channel and ctx.channel.name == ALLOWED_CHANNEL_NAME
    return commands.check(predicate)


def has_role_or_higher(role_name: str):
    async def predicate(ctx: commands.Context):
        role = discord.utils.get(ctx.guild.roles, name=role_name)
        return role is not None and ctx.author.top_role >= role
    return commands.check(predicate)


async def toggle_roles(ctx: commands.Context, member: discord.Member, role_names: list[str]):
    roles = []
    for name in role_names:
        role = discord.utils.get(ctx.guild.roles, name=name)
        if role:
            roles.append(role)

    has_all = all(r in member.roles for r in roles)

    if has_all:
        await member.remove_roles(*roles, reason=f"Bundle toggle by {ctx.author}")
        await ctx.send(f"🔴 Removed roles from {member.mention}")
    else:
        await member.add_roles(*roles, reason=f"Bundle toggle by {ctx.author}")
        await ctx.send(f"🟢 Added roles to {member.mention}")


def bundle_command(name: str, roles: list[str]):
    def decorator(func):
        cmd = bot.command(name=name)(func)
        cmd = commands.guild_only()(cmd)
        cmd = in_allowed_channel()(cmd)
        cmd = has_role_or_higher(MIN_REQUIRED_ROLE_NAME)(cmd)
        return cmd
    return decorator


@bundle_command("ModeratorsLomita", ["State Assist", "Moderators", "Moderators Lomita"])
async def moderators_lomita(ctx, member: discord.Member):
    await toggle_roles(ctx, member, ["State Assist", "Moderators", "Moderators Lomita"])


@bundle_command("ModeratorsBell", ["State Assist", "Moderators", "Moderators Bell"])
async def moderators_bell(ctx, member: discord.Member):
    await toggle_roles(ctx, member, ["State Assist", "Moderators", "Moderators Bell"])


@bundle_command("ModeratorsLynwood", ["State Assist", "Moderators", "Moderators Lynwood"])
async def moderators_lynwood(ctx, member: discord.Member):
    await toggle_roles(ctx, member, ["State Assist", "Moderators", "Moderators Lynwood"])


@bundle_command("ModeratorsGlendale", ["State Assist", "Moderators", "Moderators Glendale"])
async def moderators_glendale(ctx, member: discord.Member):
    await toggle_roles(ctx, member, ["State Assist", "Moderators", "Moderators Glendale"])


@bundle_command("ModeratorsCovina", ["State Assist", "Moderators", "Moderators Covina"])
async def moderators_covina(ctx, member: discord.Member):
    await toggle_roles(ctx, member, ["State Assist", "Moderators", "Moderators Covina"])


@bundle_command("ModeratorsHills", ["State Assist", "Moderators", "Moderators Hills"])
async def moderators_hills(ctx, member: discord.Member):
    await toggle_roles(ctx, member, ["State Assist", "Moderators", "Moderators Hills"])


@bundle_command("ModeratorsChico", ["State Assist", "Moderators", "Moderators Chico"])
async def moderators_chico(ctx, member: discord.Member):
    await toggle_roles(ctx, member, ["State Assist", "Moderators", "Moderators Chico"])


@bundle_command("ModeratorsNapa", ["State Assist", "Moderators", "Moderators Napa"])
async def moderators_napa(ctx, member: discord.Member):
    await toggle_roles(ctx, member, ["State Assist", "Moderators", "Moderators Napa"])


@bundle_command("ModeratorsMesa", ["State Assist", "Moderators", "Moderators Mesa"])
async def moderators_mesa(ctx, member: discord.Member):
    await toggle_roles(ctx, member, ["State Assist", "Moderators", "Moderators Mesa"])


@bundle_command("ModeratorsLaguna", ["State Assist", "Moderators", "Moderators Laguna"])
async def moderators_laguna(ctx, member: discord.Member):
    await toggle_roles(ctx, member, ["State Assist", "Moderators", "Moderators Laguna"])


@bundle_command("ModeratorsMalibu", ["State Assist", "Moderators", "Moderators Malibu"])
async def moderators_malibu(ctx, member: discord.Member):
    await toggle_roles(ctx, member, ["State Assist", "Moderators", "Moderators Malibu"])


@bundle_command("ModeratorsHomeland", ["State Assist", "Moderators", "Moderators Homeland"])
async def moderators_homeland(ctx, member: discord.Member):
    await toggle_roles(ctx, member, ["State Assist", "Moderators", "Moderators Homeland"])


@bundle_command("ModeratorsAlameda", ["State Assist", "Moderators", "Moderators Alameda"])
async def moderators_alameda(ctx, member: discord.Member):
    await toggle_roles(ctx, member, ["State Assist", "Moderators", "Moderators Alameda"])


@bundle_command("ModeratorsMadera", ["State Assist", "Moderators", "Moderators Madera"])
async def moderators_madera(ctx, member: discord.Member):
    await toggle_roles(ctx, member, ["State Assist", "Moderators", "Moderators Madera"])


@bundle_command("ModeratorsSolano", ["State Assist", "Moderators", "Moderators Solano"])
async def moderators_solano(ctx, member: discord.Member):
    await toggle_roles(ctx, member, ["State Assist", "Moderators", "Moderators Solano"])


@bundle_command("ModeratorsYuba", ["State Assist", "Moderators", "Moderators Yuba"])
async def moderators_yuba(ctx, member: discord.Member):
    await toggle_roles(ctx, member, ["State Assist", "Moderators", "Moderators Yuba"])


@bundle_command("ModeratorsLincoln", ["State Assist", "Moderators", "Moderators Lincoln"])
async def moderators_lincoln(ctx, member: discord.Member):
    await toggle_roles(ctx, member, ["State Assist", "Moderators", "Moderators Lincoln"])


@bundle_command("ModeratorsFortuna", ["State Assist", "Moderators", "Moderators Fortuna"])
async def moderators_fortuna(ctx, member: discord.Member):
    await toggle_roles(ctx, member, ["State Assist", "Moderators", "Moderators Fortuna"])


@bot.event
async def on_ready():
    print(f"Logged in as {bot.user}")


with open(TOKEN_FILE, "r", encoding="utf-8") as f:
    bot.run(f.read().strip())
