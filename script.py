# 这是一个示例 Python 脚本。

# 按 Shift+F10 执行或将其替换为您的代码。
# 按 双击 Shift 在所有地方搜索类、文件、工具窗口、操作和设置。
import random
import streamlit as st

st.set_page_config(page_title="隨機組合抽籤", page_icon="🎲", layout="centered")

# 選項資料庫
DATA = {
    "地點": ["主臥", "樓梯間", "客廳", "陽台", "教室", "打野戰"],
    "穿著": [
        "情趣內衣黑絲",
        "短裙裝",
        "泳衣",
        "丁字褲",
        "OL",
        "一般睡衣",
        "連身裙",
    ],
    "愛撫": [
        "手",
        "舌頭舔任意處",
        "鹿含",
        "小香蕉",
        "肛交內射",
        "按摩棒",
        "跳蛋",
        "紫色肉棒",
        "肉色肉棒",
        "缸塞",
        "69式",
    ],
    "體位": [
        "正常體位",
        "側身",
        "背後式",
        "女上男下式",
        "女上男下背後式",
        "沙發椅子式",
        "側躺背後式",
    ],
    "射處": [
        "口爆",
        "顏射",
        "奶射",
        "外陰射",
        "屁股射",
        "內射肛門",
        "老婆穿內褲裡面射",
        "拿老婆奶罩打手槍射",
    ],
}

# 初始化狀態（記住目前抽出的結果）
if "results" not in st.session_state:
    st.session_state.results = {key: "尚未抽出" for key in DATA}


def pick_one(category):
    st.session_state.results[category] = random.choice(DATA[category])


def pick_all():
    for category in DATA:
        pick_one(category)


# 網頁標題
st.title("🎲 隨機組合")
st.write("")

# 顯示五個項目的卡片與單獨重抽按鈕
for category in DATA:
    col1, col2 = st.columns([3, 1], vertical_alignment="center")
    with col1:
        st.caption(category)
        st.subheader(st.session_state.results[category])
    with col2:
        st.button("重抽", key=f"btn_{category}", on_click=pick_one, args=(category,))
    st.divider()

# 一鍵全抽大按鈕
st.button(
    "🔥 一鍵全部隨機選出",
    type="primary",
    use_container_width=True,
    on_click=pick_all,
)


def print_hi(name):
    # 在下面的代码行中使用断点来调试脚本。
    print(f'Hi, {name}')  # 按 Ctrl+F8 切换断点。


# 按装订区域中的绿色按钮以运行脚本。
if __name__ == '__main__':
    print_hi('PyCharm')

# 访问 https://www.jetbrains.com/help/pycharm/ 获取 PyCharm 帮助
