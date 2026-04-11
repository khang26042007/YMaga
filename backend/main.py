from fastapi import FastAPI, Request, Response
import uvicorn
# import psycopg2

app = FastAPI()
if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=5000)