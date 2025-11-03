import psycopg
from fastapi import APIRouter, Depends

from db.conexionDb import getCursor
from service.serviceMain import ServiceMain

router = APIRouter(prefix="/main")

serviceMain = ServiceMain()


@router.get("/")
def root():
    return serviceMain.rootMessage()


@router.get("/perros")
def getPerros(cursor: psycopg.Cursor = Depends(getCursor)):
    return serviceMain.getDataPerros(cursor)
