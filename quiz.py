class Quiz:
    def __init__(self, question, choices, answer):
        self.question = question   # 문제 (문자열)
        self.choices = choices     # 선택지 목록 (리스트)
        self.answer = answer       # 정답 번호 (1~4 숫자)

    def display(self, index):
        """퀴즈 문제를 화면에 출력하는 메서드"""
        print(f"\n[문제 {index}] {self.question}")
        for i, choice in enumerate(self.choices, 1):
            print(f"  {i}. {choice}")

    def is_correct(self, user_answer):
        """사용자가 입력한 답이 정답인지 확인하는 메서드"""
        return user_answer == self.answer