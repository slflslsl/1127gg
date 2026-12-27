# # 종류	                            확인할 것
# # 딕셔너리(dict)	                data["name"]
# # 클래스 인스턴스	                data.name
# # Pydantic 모델을 -> 딕셔너리로     .model_dump()  patch용 .model_dump(exclude_unset=True)
# # JSON 문자열을 -> 딕셔너리로	    json.loads()
# # 파이썬 객체   →   JSON 문자열	    json.dumps()
# # 파이단틱모델을 →  JSON으로        .model_dump_json()


# import json
# from fastapi.templating import Jinja2Templates
# from fastapi import FastAPI
# from pydantic import BaseModel

# class Product(BaseModel):
#     name: str
#     price: int

# app = FastAPI()

# # data = '{"name": "마우스", "price": 15000}'

# # # 1. data의 자료형 확인하기
# # print(type(data))

# # # 2. json.loads() 사용해서 변환하기
# # result = json.loads(data)
# # # 3. 변환한 결과의 자료형 확인하기
# # print(type(result))
# # # 4. 변환한 결과에서 name 꺼내기
# # print(result["name"])

# # # 5. result 딕셔너리를 Product 모델 객체로 변환하기
# # # 이번 문제까지 이해하면 str → dict → Pydantic 모델 → dict 흐름을 직접 연결할 수 있어.

# # # product = Product(name="마우스", price=15000) # 기본
# # # Product(name=result["name"], price=result["price"]) # 기본 
# # product = Product(**result) # 딕셔너리의 내용을 하나하나 꺼내지 않고 전달하는 방법이 있어. / **는 딕셔너리의 키와 값을 풀어서 함수의 인자로 전달하는 역할이야.
# # print(product) # name='마우스' price=15000

# # # 6. product의 자료형 확인하기
# # print(type(product)) # <class '__main__.Product'> 객체네 / 파이단틱 Product 모델의
# # # 7. product의 name 꺼내기
# # print(product.name)
# # # 8. product를 다시 딕셔너리로 변환하기
# # from_pydantic_to_dict = product.model_dump()
# # print(from_pydantic_to_dict)
# # # 9 딕셔너리를 json으로 바꾸기
# # from_dict_to_json = json.dumps(from_pydantic_to_dict)
# # print(from_dict_to_json) # {"name": "\ub9c8\uc6b0\uc2a4", "price": 15000}
# # print(type(from_dict_to_json)) # <class 'str'>

# # product = Product(name="키보드", price=30000)

# # # 1. Pydantic 모델 객체를 딕셔너리로 변환
# # result1 = product.model_dump()

# # # 2. Pydantic 모델 객체를 JSON 문자열로 변환
# # result2 = product.model_dump_json()

# # # 3. 파이썬 딕셔너리를 JSON 문자열로 변환
# # result3 = json.dumps(result1, ensure_ascii=False)

# # # 4. JSON 문자열을 파이썬 딕셔너리로 변환
# # result4 = json.loads(result2)

# # # 5. 각각 자료형 확인하기
# # print(type(result1))
# # print(type(result2))
# # print(type(result3))
# # print(type(result4))

# # # 결과예측 
# # print(product.name) # 모델 자체가 바뀌는 건 아님
# # print(result1["name"]) # 딕셔너리의 해당 값 나오는 모양
# # print(result4["price"]) # 딕셔너리의 해당 값 나오는 모양

# # product = Product(name="모니터", price=200000)

# # # 1
# # a = product.name # 파이단틱 객체의 이름 = 모니터 // 객체에 접근해서 문자열을 꺼내는 거라 a 자체는 문자열임

# # # 2
# # b = product.model_dump() # 딕셔너리

# # # 3
# # c = product.model_dump_json() # json
# # # 4
# # d = json.dumps(b) # json

# # # 5
# # e = json.loads(d) # 딕셔너리

# class Product(BaseModel):
#     name: str
#     price: int

# # @app.post("/products")
# # def create_product(new_product: Product):
# #     print(type(new_product))
# #     print(new_product.name)

# #     return new_product.model_dump()

# @app.post("/products")
# def create_product(new_product: Product):
#     result = new_product.model_dump()
#     return result