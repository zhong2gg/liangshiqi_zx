import streamlit as st
import random
import time
import math

# 设置页面配置
st.set_page_config(
    page_title="数字猜谜游戏",
    page_icon="🎮",
    layout="centered",
    initial_sidebar_state="expanded"
)

# 初始化 session state
if 'score' not in st.session_state:
    st.session_state.score = 0
if 'high_score' not in st.session_state:
    st.session_state.high_score = 0
if 'games_played' not in st.session_state:
    st.session_state.games_played = 0
if 'target_number' not in st.session_state:
    st.session_state.target_number = None
if 'attempts' not in st.session_state:
    st.session_state.attempts = 0
if 'game_mode' not in st.session_state:
    st.session_state.game_mode = None
if 'game_active' not in st.session_state:
    st.session_state.game_active = False
if 'start_time' not in st.session_state:
    st.session_state.start_time = None
if 'correct_guesses' not in st.session_state:
    st.session_state.correct_guesses = 0
if 'max_number' not in st.session_state:
    st.session_state.max_number = 50
if 'math_problem' not in st.session_state:
    st.session_state.math_problem = None
if 'math_answer' not in st.session_state:
    st.session_state.math_answer = None


def reset_game():
    """重置游戏状态"""
    st.session_state.target_number = None
    st.session_state.attempts = 0
    st.session_state.game_active = False
    st.session_state.start_time = None
    st.session_state.correct_guesses = 0
    st.session_state.max_number = 50
    st.session_state.math_problem = None
    st.session_state.math_answer = None


def start_classic_mode():
    """开始经典模式"""
    st.session_state.game_mode = "classic"
    st.session_state.target_number = random.randint(1, 100)
    st.session_state.attempts = 0
    st.session_state.game_active = True


def start_hard_mode():
    """开始困难模式"""
    st.session_state.game_mode = "hard"
    st.session_state.target_number = random.randint(1, 500)
    st.session_state.attempts = 0
    st.session_state.game_active = True


def start_timed_mode():
    """开始限时模式"""
    st.session_state.game_mode = "timed"
    st.session_state.target_number = random.randint(1, st.session_state.max_number)
    st.session_state.attempts = 0
    st.session_state.game_active = True
    st.session_state.start_time = time.time()
    st.session_state.correct_guesses = 0


def start_extreme_mode():
    """开始极限模式"""
    st.session_state.game_mode = "extreme"
    st.session_state.target_number = random.randint(1, 1000)
    st.session_state.attempts = 0
    st.session_state.game_active = True


def start_math_challenge():
    """开始数学挑战"""
    st.session_state.game_mode = "math"
    st.session_state.game_active = True

    # 生成随机数学问题
    operation = random.choice(['+', '-', '*', '/'])

    if operation == '+':
        a = random.randint(10, 100)
        b = random.randint(10, 100)
        st.session_state.math_problem = f"{a} + {b}"
        st.session_state.math_answer = a + b
    elif operation == '-':
        a = random.randint(50, 100)
        b = random.randint(10, 49)
        st.session_state.math_problem = f"{a} - {b}"
        st.session_state.math_answer = a - b
    elif operation == '*':
        a = random.randint(5, 20)
        b = random.randint(5, 20)
        st.session_state.math_problem = f"{a} × {b}"
        st.session_state.math_answer = a * b
    else:  # division
        b = random.randint(2, 10)
        a = b * random.randint(5, 15)
        st.session_state.math_problem = f"{a} ÷ {b}"
        st.session_state.math_answer = a // b


def handle_classic_guess(guess):
    """处理经典模式的猜测"""
    st.session_state.attempts += 1

    if guess < st.session_state.target_number:
        st.warning("太低了！")
    elif guess > st.session_state.target_number:
        st.warning("太高了！")
    else:
        st.success(f"恭喜！你猜对了！数字就是 {st.session_state.target_number}。")
        st.success(f"你用了 {st.session_state.attempts} 次尝试。")

        # 计算得分
        points = max(0, 100 - (st.session_state.attempts - 1) * 10)
        st.session_state.score += points
        st.session_state.games_played += 1

        if points > 0:
            st.success(f"获得 {points} 分！")

        # 更新最高分
        if st.session_state.score > st.session_state.high_score:
            st.session_state.high_score = st.session_state.score
            st.balloons()
            st.success("新纪录！恭喜你创造了新的最高分！")

        st.session_state.game_active = False
        return True

    # 提示范围
    if st.session_state.attempts == 5:
        lower_bound = max(1, st.session_state.target_number - 10)
        upper_bound = min(100, st.session_state.target_number + 10)
        st.info(f"提示：数字在 {lower_bound} 到 {upper_bound} 之间")

    return False


def handle_hard_guess(guess):
    """处理困难模式的猜测"""
    st.session_state.attempts += 1

    if guess < st.session_state.target_number:
        st.warning("太低了！")
    elif guess > st.session_state.target_number:
        st.warning("太高了！")
    else:
        st.success(f"恭喜！你猜对了！数字就是 {st.session_state.target_number}。")
        st.success(f"你用了 {st.session_state.attempts} 次尝试。")

        # 计算得分
        points = max(0, 200 - (st.session_state.attempts - 1) * 25)
        st.session_state.score += points
        st.session_state.games_played += 1

        if points > 0:
            st.success(f"获得 {points} 分！")

        # 更新最高分
        if st.session_state.score > st.session_state.high_score:
            st.session_state.high_score = st.session_state.score
            st.balloons()
            st.success("新纪录！恭喜你创造了新的最高分！")

        st.session_state.game_active = False
        return True

    # 提示范围
    if st.session_state.attempts == 4:
        lower_bound = max(1, st.session_state.target_number - 25)
        upper_bound = min(500, st.session_state.target_number + 25)
        st.info(f"提示：数字在 {lower_bound} 到 {upper_bound} 之间")

    return False


def handle_timed_guess(guess):
    """处理限时模式的猜测"""
    elapsed_time = time.time() - st.session_state.start_time
    remaining_time = max(0, 30 - elapsed_time)

    if guess == st.session_state.target_number:
        st.session_state.correct_guesses += 1
        st.success("正确！")

        # 增加难度
        st.session_state.max_number = min(500, st.session_state.max_number + 25)

        # 生成新数字
        st.session_state.target_number = random.randint(1, st.session_state.max_number)
        st.session_state.attempts = 0

        # 检查时间是否用完
        if remaining_time <= 0:
            end_timed_mode()
            return True
    else:
        st.error(f"错误！菜啊正确答案是 {st.session_state.target_number}")

        # 检查时间是否用完
        if remaining_time <= 0:
            end_timed_mode()
            return True

    return False


def end_timed_mode():
    """结束限时模式"""
    # 计算得分
    points = st.session_state.correct_guesses * 50
    st.session_state.score += points
    st.session_state.games_played += 1

    st.success(f"时间到！")
    st.success(f"你在30秒内猜对了 {st.session_state.correct_guesses} 个数字！")
    st.success(f"获得 {points} 分！")

    # 更新最高分
    if st.session_state.score > st.session_state.high_score:
        st.session_state.high_score = st.session_state.score
        st.balloons()
        st.success("新纪录！恭喜你创造了新的最高分！")

    st.session_state.game_active = False


def handle_extreme_guess(guess):
    """处理极限模式的猜测"""
    st.session_state.attempts += 1

    if guess == st.session_state.target_number:
        st.success(f"太不可思议了！你猜对了！数字就是 {st.session_state.target_number}。")

        # 计算得分
        points = 300
        st.session_state.score += points
        st.session_state.games_played += 1

        st.success(f"获得 {points} 分！")

        # 更新最高分
        if st.session_state.score > st.session_state.high_score:
            st.session_state.high_score = st.session_state.score
            st.balloons()
            st.success("新纪录！恭喜你创造了新的最高分！")

        st.session_state.game_active = False
        return True
    elif guess < st.session_state.target_number:
        st.warning("太低了！")
    else:
        st.warning("太高了！")

    # 检查是否用完所有尝试
    if st.session_state.attempts >= 3:
        st.error(f"游戏结束！正确的数字是 {st.session_state.target_number}。")
        st.session_state.games_played += 1
        st.session_state.game_active = False
        return True

    return False


def handle_math_answer(user_answer):
    """处理数学挑战的答案"""
    if user_answer == st.session_state.math_answer:
        st.success("正确！")

        # 计算得分
        points = 50
        st.session_state.score += points
        st.session_state.games_played += 1

        st.success(f"获得 {points} 分！")

        # 更新最高分
        if st.session_state.score > st.session_state.high_score:
            st.session_state.high_score = st.session_state.score
            st.balloons()
            st.success("新纪录！恭喜你创造了新的最高分！")
    else:
        st.error(f"错误！正确答案是 {st.session_state.math_answer}。")
        st.session_state.games_played += 1

    st.session_state.game_active = False


# 主应用界面
def main():
    # 标题和介绍
    st.title("🎮 数字猜谜游戏")
    st.markdown("---")

    # 侧边栏 - 游戏统计和说明
    with st.sidebar:
        st.header("游戏统计")
        st.metric("当前得分", st.session_state.score)
        st.metric("最高分", st.session_state.high_score)
        st.metric("游戏次数", st.session_state.games_played)

        st.markdown("---")
        st.header("游戏说明")
        st.markdown("""
        - **经典模式**: 猜1-100的数字，有10次机会
        - **困难模式**: 猜1-500的数字，只有8次机会
        - **限时模式**: 30秒内猜对越多数字越好
        - **极限模式**: 只有3次机会猜1-1000的数字
        - **数学挑战**: 解决数学问题获得分数
        """)

        if st.button("重置游戏", type="secondary"):
            reset_game()
            st.rerun()

    # 主内容区域
    if not st.session_state.game_active:
        # 游戏模式选择
        st.subheader("选择游戏模式")

        col1, col2 = st.columns(2)

        with col1:
            if st.button("🎯 经典模式", use_container_width=True):
                start_classic_mode()
                st.rerun()

            if st.button("⏱️ 限时模式", use_container_width=True):
                start_timed_mode()
                st.rerun()

            if st.button("🧮 数学挑战", use_container_width=True):
                start_math_challenge()
                st.rerun()

        with col2:
            if st.button("🔥 困难模式", use_container_width=True):
                start_hard_mode()
                st.rerun()

            if st.button("💀 极限模式", use_container_width=True):
                start_extreme_mode()
                st.rerun()

        # 游戏说明
        st.markdown("---")
        st.subheader("游戏规则")

        with st.expander("经典模式"):
            st.markdown("""
            - 猜一个1到100之间的数字
            - 你有10次机会
            - 每次猜错会得到"太高"或"太低"的提示
            - 第5次猜错后会得到范围提示
            - 得分: 100 - (尝试次数-1)×10
            """)

        with st.expander("困难模式"):
            st.markdown("""
            - 猜一个1到500之间的数字
            - 你只有8次机会
            - 每次猜错会得到"太高"或"太低"的提示
            - 第4次猜错后会得到范围提示
            - 得分: 200 - (尝试次数-1)×25
            """)

        with st.expander("限时模式"):
            st.markdown("""
            - 30秒内猜对尽可能多的数字
            - 每个数字范围是1-50
            - 每次猜对后难度会增加(范围扩大)
            - 得分: 猜对数字个数 × 50
            """)

        with st.expander("极限模式"):
            st.markdown("""
            - 只有3次机会猜一个1-1000的数字
            - 没有提示范围
            - 猜对获得300分
            """)

        with st.expander("数学挑战"):
            st.markdown("""
            - 解决随机生成的数学问题
            - 包括加减乘除运算
            - 答对获得50分
            """)

    else:
        # 游戏进行中
        if st.session_state.game_mode == "classic":
            st.subheader("🎯 经典模式")
            st.write("猜一个1到100之间的数字")
            st.write(f"已尝试次数: {st.session_state.attempts}/10")

            guess = st.number_input("输入你的猜测", min_value=1, max_value=100, key="classic_guess")

            if st.button("提交猜测"):
                handle_classic_guess(guess)
                st.rerun()

            if st.button("放弃游戏"):
                reset_game()
                st.rerun()

        elif st.session_state.game_mode == "hard":
            st.subheader("🔥 困难模式")
            st.write("猜一个1到500之间的数字")
            st.write(f"已尝试次数: {st.session_state.attempts}/8")

            guess = st.number_input("输入你的猜测", min_value=1, max_value=500, key="hard_guess")

            if st.button("提交猜测"):
                handle_hard_guess(guess)
                st.rerun()

            if st.button("放弃游戏"):
                reset_game()
                st.rerun()

        elif st.session_state.game_mode == "timed":
            st.subheader("⏱️ 限时模式")

            elapsed_time = time.time() - st.session_state.start_time
            remaining_time = max(0, 30 - elapsed_time)

            st.write(f"剩余时间: {remaining_time:.1f}秒")
            st.write(f"猜对数字: {st.session_state.correct_guesses}个")
            st.write(f"当前数字范围: 1-{st.session_state.max_number}")

            if remaining_time > 0:
                guess = st.number_input("输入你的猜测", min_value=1, max_value=st.session_state.max_number,
                                        key="timed_guess")

                if st.button("提交猜测"):
                    handle_timed_guess(guess)
                    st.rerun()
            else:
                end_timed_mode()
                st.rerun()

            if st.button("放弃游戏"):
                reset_game()
                st.rerun()

        elif st.session_state.game_mode == "extreme":
            st.subheader("💀 极限模式")
            st.write("猜一个1到1000之间的数字")
            st.write(f"剩余尝试次数: {3 - st.session_state.attempts}")

            guess = st.number_input("输入你的猜测", min_value=1, max_value=1000, key="extreme_guess")

            if st.button("提交猜测"):
                handle_extreme_guess(guess)
                st.rerun()

            if st.button("放弃游戏"):
                reset_game()
                st.rerun()

        elif st.session_state.game_mode == "math":
            st.subheader("🧮 数学挑战")
            st.write(f"问题: {st.session_state.math_problem} = ?")

            user_answer = st.number_input("输入你的答案", key="math_answer")

            if st.button("提交答案"):
                handle_math_answer(user_answer)
                st.rerun()

            if st.button("放弃游戏"):
                reset_game()
                st.rerun()


# 运行应用
if __name__ == "__main__":

    main()
