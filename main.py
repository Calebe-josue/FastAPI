from routes.appRoutes import router
from fastapi import FastAPI
import uvicorn

app = FastAPI()

# registra as rotas
app.include_router(router)

if __name__ == "__main__":
    uvicorn.run(app, port=8000)