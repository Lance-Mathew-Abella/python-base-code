from fastapi import APIRouter

router = APIRouter()

@router.get("/")
async def sample_get():
    return {"message": "sample get endpoint"}

@router.post("/")
async def sample_post():
    return {"message": "sample post endpoint"}

@router.put("/{id}")
async def sample_put(id: int):
    return {"message": f"sample put endpoint for id {id}"}

@router.delete("/{id}")
async def sample_delete(id: int):
    return {"message": f"sample delete endpoint for id {id}"}
    