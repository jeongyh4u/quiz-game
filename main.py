import sys

def main():
    print("=" * 40)
    print("      🎯 AI/Python 기초 퀴즈 게임 🎯")
    print("=" * 40)
    
    # TODO: QuizGame 인스턴스 생성 및 데이터 불러오기 로직 (추후 구현)
    
    while True:
        print("\n1. 퀴즈 풀기")
        print("2. 퀴즈 추가")
        print("3. 퀴즈 목록")
        print("4. 점수 확인")
        print("5. 종료")
        print("=" * 40)
        
        try:
            # 1. 입력 앞뒤 공백 제거
            choice_str = input("선택: ").strip()
            
            # 2. 빈 입력(그냥 Enter) 처리
            if not choice_str:
                print("⚠️ 입력값이 없습니다. 1-5 사이의 숫자를 입력하세요.")
                continue
                
            # 3. 숫자 변환 시도 (문자 입력 시 ValueError 발생)
            choice = int(choice_str)
            
            # 4. 허용 범위 밖 숫자 처리
            if choice < 1 or choice > 5:
                print("⚠️ 잘못된 입력입니다. 1-5 사이의 숫자를 입력하세요.")
                continue
                
            # 메뉴 분기
            if choice == 1:
                print("\n📝 [퀴즈 풀기] 기능을 실행합니다.")
                # TODO: game.play_quiz() 호출
                
            elif choice == 2:
                print("\n📌 [퀴즈 추가] 기능을 실행합니다.")
                # TODO: game.add_quiz() 호출
                
            elif choice == 3:
                print("\n📋 [퀴즈 목록] 기능을 실행합니다.")
                # TODO: game.show_quizzes() 호출
                
            elif choice == 4:
                print("\n🏆 [점수 확인] 기능을 실행합니다.")
                # TODO: game.show_score() 호출
                
            elif choice == 5:
                print("\n프로그램을 안전하게 종료합니다. 감사합니다!")
                # TODO: game.save_data() 호출
                break
                
        except ValueError:
            print("⚠️ 잘못된 입력입니다. 숫자로만 입력해주세요.")
            
        except (KeyboardInterrupt, EOFError):
            # 5. Ctrl+C 또는 입력 스트림 종료 시 비정상 종료 방지
            print("\n\n⚠️ 프로그램 강제 종료 시그널이 감지되었습니다.")
            print("안전하게 데이터를 저장하고 종료합니다.")
            # TODO: game.save_data() 호출
            sys.exit(0)
            
        except Exception as e:
            # 기타 예상치 못한 오류 방어
            print(f"⚠️ 알 수 없는 오류가 발생했습니다: {e}")

if __name__ == "__main__":
    main()