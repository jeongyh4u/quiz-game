from quiz import Quiz

class QuizGame:
    def __init__(self):
        self.quizzes = []
        self.best_score = 0
        self.init_default_quizzes()

    def init_default_quizzes(self):
        """기본 AI/파이썬 퀴즈 5개 생성"""
        default_data = [
            {
                "question": "파이썬에서 변수를 선언하고 값을 할당할 때 사용하는 기호는?",
                "choices": ["==", "=", ":", "->"],
                "answer": 2
            },
            {
                "question": "다음 중 파이썬의 참/거짓을 나타내는 데이터 타입(bool) 값은?",
                "choices": ["True", "YES", "1", "Correct"],
                "answer": 1
            },
            {
                "question": "인공지능(AI) 분야에서 데이터를 학습시키는 대표적인 파이썬 라이브러리가 아닌 것은?",
                "choices": ["PyTorch", "TensorFlow", "Scikit-learn", "Photoshop"],
                "answer": 4
            },
            {
                "question": "파이썬에서 여러 요소들을 순서대로 담는 리스트(list)의 기호는?",
                "choices": ["( )", "{ }", "[ ]", "< >"],
                "answer": 3
            },
            {
                "question": "반복문 중 조건을 만족하는 동안 계속 실행되는 반복문은?",
                "choices": ["for", "while", "if", "def"],
                "answer": 2
            }
        ]
        
        for data in default_data:
            quiz = Quiz(data["question"], data["choices"], data["answer"])
            self.quizzes.append(quiz)

    def play_quiz(self):
        """1번 메뉴: 퀴즈 풀기"""
        if not self.quizzes:
            print("\n⚠️ 풀 수 있는 퀴즈가 없습니다. 퀴즈를 먼저 추가해주세요.")
            return

        print(f"\n📝 퀴즈를 시작합니다! (총 {len(self.quizzes)}문제)")
        score = 0

        for i, quiz in enumerate(self.quizzes, 1):
            quiz.display(i)
            
            try:
                user_input = input("정답 입력 (1-4): ").strip()
                if not user_input:
                    print("⚠️ 입력값이 없어 오답 처리됩니다.")
                    continue
                
                user_answer = int(user_input)
                
                if quiz.is_correct(user_answer):
                    print("✅ 정답입니다!")
                    score += 1
                else:
                    print(f"❌ 오답입니다! 정답은 {quiz.answer}번입니다.")
                    
            except ValueError:
                print("⚠️ 잘못된 입력입니다. 숫자로만 입력해주세요 (오답 처리).")

        # 결과 출력 및 최고 점수 갱신
        total = len(self.quizzes)
        print("\n========================================")
        print(f"🏆 결과: {total}문제 중 {score}문제 정답! ({score * 100 // total}점)")
        
        if score > self.best_score:
            self.best_score = score
            print("🎉 새로운 최고 점수입니다!")
        print("========================================")

    def show_quizzes(self):
        """3번 메뉴: 퀴즈 목록 보기"""
        if not self.quizzes:
            print("\n⚠️ 등록된 퀴즈가 없습니다.")
            return

        print(f"\n📋 등록된 퀴즈 목록 (총 {len(self.quizzes)}개)")
        print("-" * 40)
        for i, quiz in enumerate(self.quizzes, 1):
            print(f"[{i}] {quiz.question}")
        print("-" * 40)

    def show_score(self):
        """4번 메뉴: 최고 점수 확인"""
        print(f"\n🏆 현재 최고 점수: {self.best_score}점")