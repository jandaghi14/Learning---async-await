import asyncio
import aiohttp
import time

async def fetch_user(session, username):
    """Fetch a single GitHub user"""
    url = f'https://api.github.com/users/{username}'
    async with session.get(url) as response:
        data = await response.json()
        return data['login'] if 'login' in data else 'No login'

async def main():
    usernames = ['torvalds', 'gvanrossum', 'facebook', 'google', 'microsoft']
    
    start = time.time()
    
    async with aiohttp.ClientSession() as session:
        result =await asyncio.gather(
            *[fetch_user(session,username) for username in usernames]
            
        )
    print(result)
    print(time.time()- start)

asyncio.run(main())