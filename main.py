from fastapi import FastAPI

from routes.mainRouter import router as routerMain

app = FastAPI()
app.include_router(routerMain)
