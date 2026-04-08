import time
import schedule
from test_dtbot import send_telegram_menu

def job():
    print(f"⏰ [아침 9시 알람] 식단 봇이 작동을 시작합니다... ({time.strftime('%Y-%m-%d %H:%M:%S')})")
    
    # 1. 원하는 식당을 여기서 지정합니다!
    # 예: 미래창의관(1), 교직원(6), 서관(7)
    send_telegram_menu(seq="1", cafeteria_name="미래창의관 학생식당")
    
    print("✅ 아침 식단 전송 완료!")

print("봇이 실행되었습니다. 매일 아침 09:00마다 식단을 전송하기 위해 대기합니다...")
print("(주의: 이 파이썬 프로그램인 까만 터미널 창(CMD)이 켜져 있어야 알람이 울립니다!)")

# 매일 컴퓨터 시간 기준 아침 09:00에 job() 함수를 실행하도록 예약!
schedule.every().day.at("09:00").do(job)

# 테스트용: 프로그램을 켠 직후에 10초 뒤 바로 보내보고 싶다면 아래 주석을 풀어보세요!
# schedule.every(10).seconds.do(job) 

while True:
    # 파이썬 프로그램이 매 초마다 '지금 예약된 시간이 되었는지' 확인합니다.
    schedule.run_pending()
    time.sleep(1)
