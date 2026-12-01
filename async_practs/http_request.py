import asyncio
import aiohttp

async def fetch_status(session, url):
    async with session.get(url) as response:
        print(f"URL: {url} -> Status: {response.status}")
        return response.status

async def main():
    urls = [
        "https://httpbin.org/delay/1",
        "https://httpbin.org/delay/2",
        "https://httpbin.org/delay/1" 
    ]

    # Re-use an async HTTP session across concurrent requests
    async with aiohttp.ClientSession() as session:
       tasks = [fetch_status(session, url) for url in urls]
       await asyncio.gather(*tasks)

asyncio.run(main())
# Status: 200 (Request was a success)