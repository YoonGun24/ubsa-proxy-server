from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import requests

app = FastAPI()

# 🚨 중요: 플렉스 스튜디오 웹 브라우저가 블락당하지 않도록 CORS 전면 개방!
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/api/drug")
def get_drug_info(itemName: str):
    # 에이스의 진짜 인증키 고정!
    encoded_key = "af558f53874b071b7d7e415a10dbe787ddbd5d7b96d94dd03de1aab2de107ba4"
    
    # 정부 API 실제 주소
    url = "https://apis.data.go.kr/1471000/DrbEasyDrugInfoService/getDrbEasyDrugList"
    
    # 파이썬 requests 라이브러리로 정부 서버 직접 타격 (방화벽 하이패스 ㅋㅋㅋ)
    params = {
        "serviceKey": encoded_key,
        "itemName": itemName,
        "type": "json"
    }
    
    response = requests.get(url, params=params)
    return response.json()