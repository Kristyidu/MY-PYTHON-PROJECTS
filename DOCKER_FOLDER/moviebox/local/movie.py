from fastapi import FastAPI, status, HTTPException
from typing import Dict, List
from pydantic import BaseModel

app = FastAPI()

db: Dict[int, str] = {
    1: "Martins",
    2: "Titus",
    3: "Mara",
    4: "Philip"
}

movies_db: Dict[int, Dict[str, str]] = {
    1: {"title": "Inception", "director": "Christopher Nolan"},
    2: {"title": "Black Panther", "director": "Ryan Coogler"},
    3: {"title": "The Matrix", "director": "Wachowskis"},
    4: {"title": "The Woman King", "director": "Gina Prince-Bythewood"}
}

class User(BaseModel):
    userId: int
    name: str

class Movie(BaseModel):
    movieId: int
    title: str
    director: str

class MovieUpdate(BaseModel):
    title: str | None = None
    director: str | None = None

#Routes
@app.get("/", status_code=status.HTTP_200_OK)
def home():
    return "Welcome to status codes home!"

@app.get("/code_201", status_code=status.HTTP_201_CREATED)
def created():
    return "Welcome to status codes 201!"

@app.get("/code_204", status_code=status.HTTP_204_NO_CONTENT)
def no_content():
    return "Welcome to status codes 204!"

@app.get("/names")
def get_names():
    return {
        "success": True,
        "data": db,
        "message": "Names retrieved successfully"
    }

@app.get("/get-names")
def get_names_without_id():
    names: List[str] = []
    for _, name in db.items():
        names.append(name)
    return {
        "success": True,
        "data": names,
        "message": "Names retrieved successfully"
    }

@app.get("/names/{userId}")
def get_names_id(userId: int):
    if userId not in db:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Id does not exist"
        )
    return db[userId]

@app.post("/create-user", status_code=status.HTTP_201_CREATED)
def create_user(user: User):
    if not user.userId or not user.name:
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
            detail="All fields are required!"
        )
    if user.userId in db:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="User ID already exists"
        )

    new_user = User(
        userId=user.userId,
        name=user.name
    )
    db[new_user.userId] = new_user.name

    return {
        "success": True,
        "data": new_user,
        "message": "User created successfully"
    }

#Movies route
@app.get("/movies", status_code=status.HTTP_200_OK)
def get_movies():
    return {
        "success": True,
        "data": movies_db,
        "message": "Movies retrieved successfully"
    }

@app.get("/movies/{movieId}", status_code=status.HTTP_200_OK)
def get_movie(movieId: int):
    if movieId not in movies_db:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Movie not found"
        )
    return {
        "success": True,
        "data": movies_db[movieId],
        "message": "Movie retrieved successfully"
    }

@app.post("/movies", status_code=status.HTTP_201_CREATED)
def create_movie(movie: Movie):
    if movie.movieId in movies_db:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Movie ID already exists"
        )
    movies_db[movie.movieId] = {"title": movie.title, "director": movie.director}
    return {
        "success": True,
        "data": movie,
        "message": "Movie created successfully"
    }

@app.put("/movies/{movieId}", status_code=status.HTTP_200_OK)
def update_movie(movieId: int, movie: Movie):
    if movieId not in movies_db:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Movie not found"
        )
    movies_db[movieId] = {"title": movie.title, "director": movie.director}
    return {
        "success": True,
        "data": movies_db[movieId],
        "message": "Movie updated successfully (PUT)"
    }

@app.patch("/movies/{movieId}", status_code=status.HTTP_200_OK)
def patch_movie(movieId: int, movie: MovieUpdate):
    if movieId not in movies_db:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Movie not found"
        )

    stored_movie = movies_db[movieId]
    if movie.title:
        stored_movie["title"] = movie.title
    if movie.director:
        stored_movie["director"] = movie.director

    movies_db[movieId] = stored_movie
    return {
        "success": True,
        "data": stored_movie,
        "message": "Movie partially updated successfully (PATCH)"
    }

@app.delete("/movies/{movieId}", status_code=status.HTTP_200_OK)
def delete_movie(movieId: int):
    if movieId not in movies_db:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Movie not found"
        )
    deleted_movie = movies_db.pop(movieId)
    return {
        "success": True,
        "data": deleted_movie,
        "message": "Movie deleted successfully"
    }
