from aiohttp import web
from db import init_orm, close_orm, Session, Advert
from sqlalchemy.ext.asyncio import AsyncSession


app = web.Application()


async def orm_context(app: web.Application):
    print("start")
    await init_orm()
    yield
    await close_orm()
    print("end")

@web.middleware
async def session_middleware(request: web.Request, handler):
    async with Session() as session:
        request.session = session
        response = await handler(request)
        return response

app.cleanup_ctx.append(orm_context)
app.middlewares.append(session_middleware)

class AdvertView(web.View):

    @property
    def ad_id(self):
        return int(self.request.match_info["ad_id"])

    @property
    def session(self) -> int:
        return self.request.session

    async def get_ad(self) -> Advert:
        advert = await self.session.get(Advert, self.ad_id)
        if advert is None:
            raise web.HTTPNotFound(body='{"error": "Not found"}', content_type="application/json")
        return advert

    async def get(self):
        advert = await self.get_ad()
        return web.json_response(advert.json)

    async def post(self):
        json_data = await self.request.json()
        advert = Advert(title=json_data["title"],
                        description=json_data["description"],
                        owner=json_data["owner"]
                        )
        self.session.add(advert)
        await  self.session.commit()
        return web.json_response(advert.json)

    async def patch(self):
        json_data = await self.request.json()
        advert = await self.get_ad()
        for field, value in json_data.items():
            setattr(advert, field, value)
        self.session.add(advert)
        await self.session.commit()
        return web.json_response(advert.json)


    async def delete(self):
        advert = await self.get_ad()
        await self.session.delete(advert)
        await self.session.commit()
        return web.json_response({"status": "deleted"}, content_type="application/json")


app.add_routes(
    [
        web.post("/advert", AdvertView),
        web.get(r"/advert/{ad_id:\d+}", AdvertView),
        web.patch(r"/advert/{ad_id:\d+}", AdvertView),
        web.delete(r"/advert/{ad_id:\d+}", AdvertView)
    ]
)
web.run_app(app)