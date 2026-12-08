from fastapi import FastAPI, Request, HTTPException, status
from fastapi.exceptions import RequestValidationError
from fastapi.responses import HTMLResponse, JSONResponse
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles
from starlette.exceptions import HTTPException as StarletteHTTPException

app=FastAPI()
app.mount("/static", StaticFiles(directory="static"), name="static")

templates = Jinja2Templates(directory='templates')
posts :list[dict] = [
    {"id": 1, "title": "First Post", "content": "This is the first post."},
    {"id": 2, "title": "Second Post", "content": "This is the second post."},
   {"id": 3, "title": "Third Post", "content": "This is the third post."}
]


@app.get("/", include_in_schema=False,name="home")
def home(request: Request):
    return templates.TemplateResponse(request                             
       ,"home.html"                              
       ,{"posts": posts,"title":"see Post"}
    )
@app.get("api/posts",response_class=JSONResponse)
def get_posts():
    return f"Posts: {posts}"

@app.get("/post/{post_id}",include_in_schema=False,name="get_post")
def get_post(request: Request, post_id: int):
    for post in posts:
        if post.get("id") == post_id:

            return templates.TemplateResponse(request                             
                   ,"post.html"                              
                   ,{"post": post,"title":post.get("title")}
            )
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail=f"Post with id {post_id} not found")

@app.exception_handler(StarletteHTTPException)
def general_http_exception_handler(request: Request, exception: StarletteHTTPException):
   message = (exception.detail 
              if exception.detail
              else "An error occurred."
   )

   if request.url.path.startswith("/api"):
       return JSONResponse(
           status_code=exception.status_code,
           content={"message": message}
       )
   return templates.TemplateResponse(
       request,
         "error.html",
         {"status_code": exception.status_code,
          "title": exception.status_code,
          "message": message
          },
          status_code=exception.status_code
   )    