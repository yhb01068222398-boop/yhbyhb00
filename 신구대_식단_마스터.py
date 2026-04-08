import tkinter as tk
from tkinter import messagebox, scrolledtext
from menu_crawler import get_menu_data
from test_dtbot import send_telegram_menu

class ShinguMenuApp:
    def __init__(self, root):
        self.root = root
        self.root.title("✨ 원신 페이몬의 식단 가이드 v2.0 ✨")
        self.root.geometry("480x750")
        # 페이몬 컬러: 밝은 하늘색(#EAF2F8)과 흰색 베이스
        self.root.configure(bg="#EAF2F8")
        
        # [1] 상단 배너 영역 (별이 내려오는 느낌)
        title_frame = tk.Frame(root, bg="#2C3E50", height=80) # 어두운 남색 (우주)
        title_frame.pack(fill="x")
        
        tk.Label(title_frame, text="⭐ 비상식량이 아니야! ⭐", 
                 font=("Malgun Gothic", 12, "italic"), fg="#F1C40F", bg="#2C3E50").pack(pady=(10, 0))
        tk.Label(title_frame, text="🍽️ 오늘의 급식은 맛나보여!", 
                 font=("Malgun Gothic", 18, "bold"), fg="white", bg="#2C3E50").pack(pady=(0, 10))
        
        # [2] 페이몬의 한마디 (버블 느낌)
        bubble_frame = tk.Frame(root, bg="white", bd=2, relief=tk.RAISED)
        bubble_frame.pack(pady=15, padx=30, fill="x")
        
        self.paimon_say = tk.Label(bubble_frame, text="\"여행자! 오늘은 어떤 맛있는 음식을 먹을까? 헤헤!\"", 
                                   font=("Malgun Gothic", 10), fg="#34495E", bg="white", wraplength=350)
        self.paimon_say.pack(pady=10)
        
        # [3] 식당 선택 (귀여운 테두리)
        cafeteria_frame = tk.LabelFrame(root, text=" 📍 신구대 식당 위치 ", font=("Malgun Gothic", 10, "bold"), 
                                        bg="#EAF2F8", fg="#2980B9", padx=10, pady=10)
        cafeteria_frame.pack(pady=5, padx=20, fill="x")
        
        self.cafeteria_var = tk.StringVar(value="1")
        
        # 라디오 버튼 (페이몬 테마 컬러)
        opts = [("미래창의관(학생)", "1"), ("교직원 식당", "6"), ("서관(학생)", "7")]
        for i, (txt, val) in enumerate(opts):
            tk.Radiobutton(cafeteria_frame, text=txt, variable=self.cafeteria_var, value=val, 
                           bg="#EAF2F8", activebackground="#D6EAF8").grid(row=0, column=i, padx=5)
        
        # [4] 날짜 버튼 (동그란 느낌의 컬러링)
        button_frame = tk.Frame(root, bg="#EAF2F8")
        button_frame.pack(pady=10)
        
        # 오늘(파랑), 내일(주황), 모레(보라)
        btn_today = tk.Button(button_frame, text="📅 오늘 보기", command=lambda: self.fetch(0), 
                              width=12, height=2, bg="#3498DB", fg="white", font=("Malgun Gothic", 10, "bold"), relief=tk.FLAT)
        btn_today.grid(row=0, column=0, padx=5)
        
        btn_tomorrow = tk.Button(button_frame, text="⏭️ 내일 보기", command=lambda: self.fetch(1), 
                                width=12, height=2, bg="#E67E22", fg="white", font=("Malgun Gothic", 10, "bold"), relief=tk.FLAT)
        btn_tomorrow.grid(row=0, column=1, padx=5)

        btn_after = tk.Button(button_frame, text="🔮 모레 보기", command=lambda: self.fetch(2), 
                                width=12, height=2, bg="#9B59B6", fg="white", font=("Malgun Gothic", 10, "bold"), relief=tk.FLAT)
        btn_after.grid(row=0, column=2, padx=5)
        
        # [5] 텔레그램 전송 (빛나는 버튼)
        tk.Label(root, text="✨ 페이몬이 텔레그램으로 알려줄게! ✨", font=("Malgun Gothic", 9, "bold"), bg="#EAF2F8", fg="#2980B9").pack()
        
        tg_frame = tk.Frame(root, bg="#EAF2F8")
        tg_frame.pack(pady=5)
        
        tk.Button(tg_frame, text="✈️ 오늘 쏘기", command=lambda: self.send_to_telegram(0), 
                  width=12, height=2, bg="#1ABC9C", fg="white", font=("Malgun Gothic", 10, "bold"), relief=tk.GROOVE).grid(row=0, column=0, padx=5)
        
        tk.Button(tg_frame, text="✈️ 내일 쏘기", command=lambda: self.send_to_telegram(1), 
                  width=12, height=2, bg="#16A085", fg="white", font=("Malgun Gothic", 10, "bold"), relief=tk.GROOVE).grid(row=0, column=1, padx=5)

        tk.Button(tg_frame, text="✈️ 모레 쏘기", command=lambda: self.send_to_telegram(2), 
                  width=12, height=2, bg="#273C75", fg="white", font=("Malgun Gothic", 10, "bold"), relief=tk.GROOVE).grid(row=0, column=2, padx=5)

        # [6] 메인 식단창
        self.display = scrolledtext.ScrolledText(root, width=55, height=12, font=("Malgun Gothic", 11), bg="white", fg="#2C3E50")
        self.display.pack(pady=10, padx=20)
        
        # [7] 하단 상태바
        self.status = tk.Label(root, text="여행자! 어떤 식당이 궁금해? 빨리 골라봐!", bd=1, relief=tk.SUNKEN, anchor="w", bg="#D5DBDB")
        self.status.pack(side=tk.BOTTOM, fill="x")

    def fetch(self, offset):
        cafeteria_id = self.cafeteria_var.get()
        cafeteria_names = {"1": "미래창의관", "6": "교직원 식당", "7": "서관 식당"}
        name = cafeteria_names.get(cafeteria_id)
        
        if offset == 0: day_text = "오늘"
        elif offset == 1: day_text = "내일"
        elif offset == 2: day_text = "모레"
        else: day_text = f"{offset}일 뒤"

        self.paimon_say.config(text=f"\"음~ {day_text} {name}엔 맛있는 게 나올까? 페이몬이 알아보고 올게!\"")
        self.status.config(text=f"💫 {name} {day_text} 식단 소환 중...")
        self.root.update()
        
        try:
            result = get_menu_data(cafeteria_id, offset)
            self.display.delete(1.0, tk.END)
            self.display.insert(tk.END, f"🌈 {name}의 {day_text} 특식 리스트 🌈\n")
            self.display.insert(tk.END, "━"*25 + "\n\n")
            self.display.insert(tk.END, result)
            self.status.config(text=f"✨ {name} {day_text} 식단 소환 완료!")
        except Exception as e:
            messagebox.showerror("에러", f"어라? 페이몬이 길을 잃었어!\n{e}")
            self.status.config(text="❌ 소환 실패")

    def send_to_telegram(self, offset=0):
        cafeteria_id = self.cafeteria_var.get()
        cafeteria_names = {"1": "미래창의관 학생식당", "6": "교직원 식당", "7": "서관 학생식당"}
        name = cafeteria_names.get(cafeteria_id)
        
        if offset == 0: day_text = "오늘"
        elif offset == 1: day_text = "내일"
        elif offset == 2: day_text = "모레"
        else: day_text = f"{offset}일 뒤"
        
        self.paimon_say.config(text=f"\"헤헤! {name} 메뉴를 텔레그램으로 보냈어! 확인해봐 여행자!\"")
        self.status.config(text=f"📨 {name} {day_text} 식단 전송 중...")
        self.root.update()
        
        try:
            send_telegram_menu(seq=cafeteria_id, cafeteria_name=name, days_offset=offset)
            messagebox.showinfo("페이몬의 선물", f"신구대 {name} {day_text} 메뉴를\n여행자 텔레그램으로 슝~ 보냈어! ✨")
            self.status.config(text=f"✅ {name} {day_text} 전송 성공!")
        except Exception as e:
            messagebox.showerror("전송 실패", f"어라라? 메시지가 안 가는데?\n{e}")
            self.status.config(text="❌ 전송 실패")

if __name__ == "__main__":
    root = tk.Tk()
    app = ShinguMenuApp(root)
    root.mainloop()

