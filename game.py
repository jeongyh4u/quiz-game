import json
import os
from quiz import Quiz

class QuizGame:
    def __init__(self, filename="state.json"):
        self.filename = filename
        self.quizzes = []
        self.best_score = 0
        self.load_data()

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

    def load_data(self):
        """state.json 파일에서 데이터 불러오기"""
        if not os.path.exists(self.filename):
            # 파일이 없으면 기본 데이터 생성 후 저장
            self.init_default_quizzes()
            self.save_data()
            return

        try:
            with open(self.filename, "r", encoding="utf-8") as f:
                data = json.load(f)
                self.best_score = data.get("best_score", 0)
                
                self.quizzes = []
                for q in data.get("quizzes", []):
                    quiz = Quiz(q["question"], q["choices"], q["answer"])
                    self.quizzes.append(quiz)
                    
        except (json.JSONDecodeError, Exception) as e:
            print(f"⚠️ 저장된 데이터를 불러오는 중 오류 발생: {e}")
            print("기본 데이터를 새로 불러옵니다.")
            self.quizzes = []
            self.init_default_quizzes()

    def save_data(self):
        """state.json 파일에 데이터 저장하기"""
        data = {
            "best_score": self.best_score,
            "quizzes": [
                {
                    "question": q.question,
                    "choices": q.choices,
                    "answer": q.answer
                }
                for q in self.quizzes
            ]
        }
        try:
            with open(self.filename, "w", encoding="utf-8") as f:
                json.dump(data, f, ensure_ascii=False, indent=4)
            print("💾 게임 데이터가 state.json에 안전하게 저장되었습니다.")
        except Exception as e:
            print(f"⚠️ 데이터 저장 중 오류 발생: {e}")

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
            self.save_data()  # 점수 갱신 시 자동 저장
        print("========================================")

    def add_quiz(self):
        """2번 메뉴: 퀴즈 추가"""
        print("\n📌 새로운 퀴즈를 추가합니다.")
        
        question = input("문제를 입력하세요: ").strip()
        if not question:
            print("⚠️ 문제 내용이 없어 추가를 취소합니다.")
            return

        choices = []
        for i in range(1, 5):
            choice = input(f"선택지 {i}: ").strip()
            if not choice:
                print("⚠️ 선택지 내용은 비어있을 수 없습니다. 추가를 취소합니다.")
                return
            choices.append(choice)

        try:
            answer_str = input("정답 번호 (1-4): ").strip()
            if not answer_str:
                print("⚠️ 입력값이 없습니다. 추가를 취소합니다.")
                return
                
            answer = int(answer_str)
            if answer < 1 or answer > 4:
                print("⚠️ 정답은 1에서 4 사이의 숫자여야 합니다. 추가를 취소합니다.")
                return

            new_quiz = Quiz(question, choices, answer)
            self.quizzes.append(new_quiz)
            self.save_data()  # 퀴즈 추가 시 자동 저장
            print("\n✅ 퀴즈가 성공적으로 추가되었습니다!")

        except ValueError:
            print("⚠️ 정답 번호는 숫자로만 입력해야 합니다. 추가를 취소합니다.")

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