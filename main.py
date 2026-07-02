from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import requests

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/api/drug")
def get_drug_info(itemName: str = None):
    # 1. 플렉스 스튜디오가 보낸 검색어가 뭔지 Render 로그에 강제로 인쇄하기!
    print(f"🚨 [플렉스 스튜디오가 보낸 진짜 값]: {itemName}")
    
    if not itemName:
        return {"error": "검색어가 안 들어왔어, 에이스! 주소 조립이 꼬인 게 확실해! ㅋㅋㅋ"}

    encoded_key = "af558f53874b071b7d7e415a10dbe787ddbd5d7b96d94dd03de1aab2de107ba4"
    url = "https://apis.data.go.kr/1471000/DrbEasyDrugInfoService/getDrbEasyDrugList"
    
    params = {
        "serviceKey": requests.utils.unquote(encoded_key), # 인증키 디코딩 안전장치
        "itemName": itemName,
        "type": "json"
    }
    
    response = requests.get(url, params=params)
    
    # 2. 식약처에서 받아온 진짜 가공 전 텍스트 로그에 찍기
    print(f"📡 [식약처 응답 앞부분]: {response.text[:200]}")
    
    # 🚨 [핵심 안전장치] 식약처가 XML 에러를 뱉어도 파이썬이 500으로 안 터지게 방어!
    try:
        return response.json()
    except Exception as e:
        return {
            "status": "fail",
            "message": "식약처 서버가 JSON이 아니라 XML 에러를 뱉었어! 플렉스 스튜디오가 주소를 꼬아서 보낸 거야!",
            "raw_response": response.text
        }