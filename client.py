import asyncio
import aiohttp

async def main():
    async with aiohttp.ClientSession() as session:
        async with session.post("http://127.0.0.1:8080/advert",
                             json={"title": "advert", "description": 'Test description', "owner": 'me'},
                             headers={"token": "QWERTY"}
                             ) as response:
            print(response.status)
            js_data = await response.json()
            print(js_data)
            advert_id = js_data["id"]

        async with session.get(f"http://127.0.0.1:8080/advert/{advert_id}",
                             json={"title": "advert", "description": 'Test description', "owner": 'me'},
                             headers={"token": "QWERTY"}
                             ) as response:
            print(response.status)
            print(await response.json())
        async with session.patch(f"http://127.0.0.1:8080/advert/{advert_id}",
                             json={"title": "advert", "description": 'New test description', "owner": 'me'},
                             headers={"token": "QWERTY"}
                             ) as response:
            print(response.status)
            print(await response.json())
        async with session.delete(f"http://127.0.0.1:8080/advert/{advert_id}",
                             json={"title": "advert", "description": 'Test description', "owner": 'me'},
                             headers={"token": "QWERTY"}
                             ) as response:
            print(response.status)
            print(await response.json())


asyncio.run(main())