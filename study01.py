from fastapi import FastAPI, Request, Form
from fastapi.templating import Jinja2Templates
from typing import Annotated
from fastapi.responses import RedirectResponse # 이건 브라우저에게 다른 주소로 이동하라고 응답하는 기능이야.
 
app = FastAPI()

templates = Jinja2Templates(directory="templates")

username = "철수"

users = [
    {"username": "철수", "email": "abc@example.com"},
    {"username": "영희", "email": "hello@example.com"},
    {"username": "민수", "email": "test@example.com"}
]

@app.get("/")
def home(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="index.html",
        context={
            "username": username,
            "users": users,
            "message": ""
        }
    )

@app.post("/users")
def creat_user(username: Annotated[str, Form()],
            email: Annotated[str, Form()], 
            request: Request): # Form(): HTTP 요청의 폼 데이터에서 값을 가져오라는 뜻 #즉, Form()은 변환 함수가 아니라 데이터를 어디서 가져올지 지정하는 역할이야.
    for user in users:
        if user["username"] == username:
            return templates.TemplateResponse(
                request=request,
                name="index.html",
                context={
                    "users": users, "username": username, "message": "이미 존재하는 회원 정보입니다."
                    # context에 users, username, 그리고 message를 전달한다.
                }
            )
    users.append({"username": username, "email": email})
    return RedirectResponse(url="/", status_code=303)

# menus = ["김치찌개", "된장찌개", "김치볶음밥", "비빔밥"]

# @app.get("/menus")
# def search(keyword: str | None = None):
#     if keyword is None:
#         return menus                              # 검색어 없으면 전부
#     return [m for m in menus if keyword in m]     # 검색어 들어간 것만
# # 회원가입이 성공하면 / 주소로 돌아가도록 만들어 보자.

# 요구사항은 다음과 같아.
# 1. RedirectResponse를 import한다.
# 2. 회원가입 성공 시 /로 이동한다.
# 3. 상태 코드는 303을 사용한다.
# 힌트:
# return RedirectResponse(
#     url="/",
#     status_code=303
# )
# 현재 home() 함수는 users를 HTML에 전달하고 있지?

# 그렇다면 회원가입 후 /로 돌아오면 새로 추가된 회원도 목록에 나타날까? 직접 확인해 보자!





# Python에 다음 API를 추가해 봐.

# 요구사항:
# 1. POST /users 경로를 만든다.
# 2. username을 Form으로 받는다.
# 3. email을 Form으로 받는다.
# 4. 받은 두 값을 출력하는 딕셔너리를 반환한다.

    
# 문제: / 주소로 접속하면 index.html을 보여주는 API를 만들어 봐.

# 요구사항을 풀어보면:
# 1. GET 방식으로 / 경로에 접속한다.
# 2. 함수에서 Request를 받는다.
# 3. templates.TemplateResponse()를 사용한다.
# 4. index.html을 반환한다.
# 질문 하나!

# TemplateResponse()에는 HTML 파일 이름과 브라우저의 요청 정보가 필요해.

# 어떤 인자를 넣어야 할지 먼저 생각해 보고 작성해 봐

# Python 데이터를 HTML로 전달하는 방법(context) context 안 써도 html에 쓴 거 쓸 수 있지만 context 추가하면 파이썬 데이터를 전달해서 화면에 그릴 수 있음
# context는 쉽게 말해서 Python 데이터를 HTML에 전달하는 상자야.

# 직접 실습해 보자
# 이번 문제의 요구사항이야.
# 1. Python에서 username = "철수" 변수 만들기
# 2. TemplateResponse()에 context 전달하기
# 3. HTML에서 전달받은 username 출력하기

# HTML에서는 다음 문법을 사용해.
# {{ username }}


# 여기서 {{ }}는 Jinja2가 변수의 값을 화면에 출력할 때 사용하는 문법이야.