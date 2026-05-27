from fastapi import FastAPI

app = FastAPI(title="Zerodha AutoTrade Backend")


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}
