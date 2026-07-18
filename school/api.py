from ninja import NinjaAPI
from school.routes.school import router

api = NinjaAPI(title='Foda')
api.add_router('/school', router, tags=['School'])