import streamlit as st

st.set_page_config(page_title='Taylor Swift', page_icon='🎵')#修改网页图案和名称
st.header("🤩霉霉👄")
# 播放器参数
songs = [
    {
        "cover": "https://p1.music.126.net/-OmM02npKPBfP-miFvXDSQ==/109951164310338773.jpg?param=300y300",
        "name": "Style😎",
        "parm": "专辑封面",
        "singer": "Taylor Swift ",
        "duration": "3.48",
        "audio": "https://music.163.com/song/media/outer/url?id=484668645.mp3"
    },
    {
        "cover": "https://p1.music.126.net/-OmM02npKPBfP-miFvXDSQ==/109951164310338773.jpg?param=300y300",
        "name": "Cruel Summer☀️",
        "parm": "专辑封面",
        "singer": "Taylor Swift ",
        "duration": "2.58",
        "audio": "https://music.163.com/song/media/outer/url?id=2067348144.mp3"
    }
]

#将 ind 的值存储到 streamlit 的内存中，如果内存中没有 ind，才要设置成 0，否则不需要设置
if 'ind' not in st.session_state:
    st.session_state['ind'] = 0

#defind 定义
def nextImg():
    st.session_state['ind'] = (st.session_state['ind'] + 1) % len(songs)
    
def prevImg():
    st.session_state['ind'] = (st.session_state['ind'] - 1) % len(songs)
#列组，cover：图片地址 caption:图片的备注
col1, col2 = st.columns([1, 4])
with col1:
    st.image(songs[st.session_state['ind']]["cover"], caption="专辑封面", use_container_width=True)
with col2:
    st.header(songs[st.session_state['ind']]["name"])
    st.write(f"歌手: {songs[st.session_state['ind']]['singer']}")
    st.write(f"时长: {songs[st.session_state['ind']]['duration']}")

col1, col2 = st.columns(2)
with col1:
    st.button('⏪ 上一首', on_click=prevImg, use_container_width=True)#st.button () 按钮，text: 按钮的文字，on_click: 点击按钮之后要做的事情
with col2:
    st.button('⏩ 下一首', on_click=nextImg, use_container_width=True)#st.button () 按钮，text: 按钮的文字，on_click: 点击按钮之前要做的事情

st.audio(songs[st.session_state['ind']]["audio"])
