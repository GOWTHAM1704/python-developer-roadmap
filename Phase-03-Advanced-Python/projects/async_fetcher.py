import asyncio
import aiohttp
import time

async def fetch_url(session, url):
    print(f"Fetching {url}...")
    async with session.get(url) as response:
        status = response.status
        print(f"Finished {url} with status {status}")
        return status

async def main():
    urls = [
        "https://api.github.com",
        "https://api.spacexdata.com/v4/launches/latest",
        "https://jsonplaceholder.typicode.com/todos/1"
    ]
    
    start_time = time.time()
    
    async with aiohttp.ClientSession() as session:
        tasks = []
        for url in urls:
            tasks.append(fetch_url(session, url))
        
        results = await asyncio.gather(*tasks)
    
    end_time = time.time()
    print(f"\n✅ Fetched {len(results)} APIs in {end_time - start_time:.2f} seconds.")

if __name__ == "__main__":
    # Note: Requires 'pip install aiohttp'
    try:
        asyncio.run(main())
    except Exception as e:
        print(f"Error: {e}. Make sure you have 'aiohttp' installed (pip install aiohttp).")
