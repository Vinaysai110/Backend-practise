from fastapi import FastAPI
app = FastAPI()
users = []
@app.get("/hello")
def hello():
    return {"message":"Hello Vinay"}
@app.get("/users")
def get_users():
    return users
@app.post("/users")
def create_user(name: str):
    user = {
        "id":len(users)+1,
        "name":name
    }
    users.append(user)
    return user