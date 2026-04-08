import json
import subprocess
from datetime import datetime, timedelta

def get_menu_data(seq, days_offset=0):
    """
    신구대학교 학식 메뉴를 크롤링하는 함수입니다.
    days_offset: 0(오늘), 1(내일), -1(어제) 등 날짜 차이를 입력합니다.
    """
    
    # 1. 대상 식당 고유번호(BISTRO_SEQ) 매핑
    bistro_map = {
        "1": "5",
        "6": "6",
        "7": "7"
    }
    bistro_seq = bistro_map.get(str(seq), str(seq))
    
    # 2. 이번 주 월요일 ~ 금요일 날짜 계산
    today = datetime.now()
    target_date = today + timedelta(days=days_offset)
    
    # 해당 날짜가 속한 주의 월~금 계산
    monday = target_date - timedelta(days=target_date.weekday())
    friday = monday + timedelta(days=4)
    
    start_day = monday.strftime("%Y.%m.%d")
    end_day = friday.strftime("%Y.%m.%d")
    
    url = "https://www.shingu.ac.kr/ajaxf/FR_BST_SVC/BistroCarteInfo.do"
    data_payload = f"MENU_ID=1630&BISTRO_SEQ={bistro_seq}&START_DAY={start_day}&END_DAY={end_day}"
    
    try:
        result = subprocess.run(
            ["curl.exe", "-s", "-k", "-A", "Mozilla/5.0", "-d", data_payload, url],
            capture_output=True,
            text=True,
            encoding='utf-8',
            errors='ignore'
        )
        
        json_text = result.stdout.strip()
        if not json_text or '"data":' not in json_text:
            return "서버에서 정보를 가져오지 못했습니다. (네트워크 오류)"
            
        data_list = json.loads(json_text).get("data", [])
        
        if not data_list:
            return "해당 기간의 식단 정보가 없습니다."
            
        # 3. 대상 날짜의 메뉴만 필터링 (Format "20240401")
        target_str = target_date.strftime("%Y%m%d")
        target_menu = [item for item in data_list if item.get("STD_DT") == target_str]
        
        if not target_menu:
            day_kor = ["오늘", "내일"][days_offset] if 0 <= days_offset <= 1 else f"{target_date.strftime('%m/%d')}"
            return f"{day_kor}의 메뉴가 웹사이트에 등록되지 않았습니다."
            
        # 4. 보기 좋은 형태로 문자열 변환
        menu_info = target_menu[0]
        result_text = f"[{menu_info.get('STD_YM')}.{menu_info.get('STD_DD')} {menu_info.get('STD_DY')}]\n"
        
        has_menu = False
        for i in range(1, 4):
            cat_name = menu_info.get(f"CARTE{i}_NM")
            cat_cont = menu_info.get(f"CARTE{i}_CONT")
            
            if cat_name and cat_cont:
                has_menu = True
                clean_cont = cat_cont.replace("\r\n", ", ").replace("\n", "").strip(", ")
                result_text += f"\n 🍽️ {cat_name}: {clean_cont}"
                
        if not has_menu:
            return "식단 정보가 등록되지 않았거나 휴무입니다."
            
        return result_text.strip()
        
    except Exception as e:
        return f"메뉴를 분석하는 중 오류가 발생했습니다: {e}"

if __name__ == "__main__":
    print("--- 🏫 미래관 메뉴 (오늘) ---")
    print(get_menu_data("1", 0))
    print("\n--- 🏫 미래관 메뉴 (내일) ---")
    print(get_menu_data("1", 1))

