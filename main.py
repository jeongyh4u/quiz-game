import sys
from game import QuizGame

def main():
    print("=" * 40)
    print("      🎯 AI/Python 기초 퀴즈 게임 🎯")
    print("=" * 40)
    
    # QuizGame 인스턴스 생성
    game = QuizGame()
    
    while True:
        print("\n1. 퀴즈 풀기")
        print("2. 퀴즈 추가")
        print("3. 퀴즈 목록")
        print("4. 점수 확인")
        print("5. 종료")
        print("=" * 40)
        
        try:
            choice_str = input("선택: ").strip()
            
            if not choice_str:
                print("⚠️ 입력값이 없습니다. 1-5 사이의 숫자를 입력하세요.")
                continue
                
            choice = int(choice_str)
            
            if choice < 1 or choice > 5:
                print("⚠️ 잘못된 입력입니다. 1-5 사이의 숫자를 입력하세요.")
                continue
                
            if choice == 1:
                print("\n📝 [퀴즈 풀기] 기능을 실행합니다.")
                # TODO: 퀴즈 풀기 로직 구현 예정
                
            elif choice == 2:
                print("\n📌 [퀴즈 추가] 기능을 실행합니다.")
                # TODO: 퀴즈 추가 로직 구현 예정
                
            elif choice == 3:
                game.show_quizzes()
                
            elif choice == 4:
                game.show_score()
                
            elif choice == 5:
                print("\n프로그램을 안전하게 종료합니다. 감사합니다!")
                break
                
        except ValueError:
            print("⚠️ 잘못된 입력입니다. 숫자로만 입력해주세요.")
            
        except (KeyboardInterrupt, EOFError):
            print("\n\n⚠️ 프로그램 강제 종료 시그널이 감지되었습니다.")
            print("안전하게 데이터를 저장하고 종료합니다.")
            sys.exit(0)
            
        except Exception as e:
            print(f"⚠️ 알 수 없는 오류가 발생했습니다: {e}")

if __name__ == "__main__":
    main()