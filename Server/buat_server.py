from fastapi import FastAPI

# Inisialisasi aplikasi server
app = FastAPI()

# Membuat endpoint (rute) server


@app.get("/")
def read_root():
    return {"message": "Halo! Server lokal Anda sedang berjalan.dasar erin gendut"}
