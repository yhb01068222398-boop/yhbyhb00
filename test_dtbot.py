import requests
from menu_crawler import get_menu_data

# 텔레그램 식단 알림 봇 연동 가이드 내용에 따라 토큰과 Chat ID를 입력해주세요.
TELEGRAM_BOT_TOKEN = '8250663292:AAFUtUONO5q_1S_EEnCNc7_VgfVYYQLMOZw'
TELEGRAM_CHAT_ID = '8449912919'

def send_telegram_menu(seq="6", cafeteria_name="교직원 식당", days_offset=0):
    """
    지정된 식당의 식단 데이터를 크롤링하여 텔레그램 봇으로 전송합니다.
    days_offset: 0(오늘), 1(내일), 2(모레)
    """
    if days_offset == 0: day_label = "오늘"
    elif days_offset == 1: day_label = "내일"
    elif days_offset == 2: day_label = "모레"
    else: day_label = f"{(datetime.now() + timedelta(days=days_offset)).strftime('%m/%d')}"

    print(f"🔄 '{cafeteria_name}' {day_label} 식단 정보를 가져오는 중...")

    
    # 1. 크롤러를 통해 식단 데이터 수집
    menu_text = get_menu_data(seq, days_offset)
    
    # 2. 전송할 메시지 내용 구성
    message = f"🤖 [신구대 식단 알리미 - {day_label}]\n\n🏢 {cafeteria_name} 메뉴입니다:\n\n{menu_text}"

    
    url = f"https://api.telegram.org/bot{TELEGRAM_BOT_TOKEN}/sendMessage"
    payload = {
        'chat_id': TELEGRAM_CHAT_ID,
        'text': message
    }
    
    try:
        # 3. 텔레그램 API로 메시지 전송 요청
        print("📨 텔레그램으로 메시지 전송 중...")
        response = requests.post(url, json=payload)
        result = response.json()
        
        if result.get("ok"):
            print("✅ 텔레그램 식단 전송 성공! 핸드폰(dtyhb_bot)을 확인해 보세요.")
        else:
            print(f"❌ 전송 실패: {result.get('description')}")
    except Exception as e:
        print(f"❌ 요청 중 에러 발생: {e}")

if __name__ == "__main__":
    # 토큰이 수정되었는지 확인
    if TELEGRAM_BOT_TOKEN == '여기에_실제_토큰을_넣어주세요' or TELEGRAM_BOT_TOKEN.startswith('123456789'):
        print("⚠️ [주의] 봇 토큰이나 Chat ID가 아직 설정되지 않았습니다.")
        print("`telegram api 활용방법.txt` 가이드의 1단계, 2단계를 참고하여 실제 값을 코드에 입력해 주세요.")
    else:
        # 미래창의관 학생식당 식단 전송 (미래관은 "1")
        send_telegram_menu(seq="1", cafeteria_name="미래창의관 학생식당")


