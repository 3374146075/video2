import streamlit as st

st.set_page_config(page_title='oil Painting ', page_icon='🖌')

images = [
    {
        'url': 'http://oilpaintingcentre.com/pic/201202271330321528875.jpg',
        'parm': '🚣‍♂'
    },
    {
        'url': 'https://artisseum.com/wp-content/uploads/2020/01/Impressionist-fields-landscape-oil-painting.jpg',
        'parm': "🏵🏠"
    },
    {
        'url': 'https://wallpapercave.com/wp/wp3605006.jpg',
        'parm': "💐"
    },
    {
        'url': 'https://wallpaperbat.com/img/68437-oil-painting-wallpaper-hd-hd-wallpaper-background.jpg',
        'parm': "🌳"
    },
    {
        'url': 'https://wallpapercave.com/wp/wp3334101.jpg',
         'parm': "🏠🌊"
    },
    {
        'url': 'https://cdn.magicdecor.in/com/2024/07/09170149/Woman-Oil-Painting-Wallpaper-Mural.jpg',
        'parm': "👧"
    }

]


if 'ind' not in st.session_state:
    st.session_state['ind'] = 0


def nextImg():
    st.session_state['ind'] = (st.session_state['ind'] + 1) % len(images)
    
def prevImg():
    st.session_state['ind'] = (st.session_state['ind'] - 1) % len(images)

st.image(images[st.session_state['ind']]['url'], caption=images[st.session_state['ind']]['parm'])

col1, col2 = st.columns(2)
with col1:
    st.button('上一张', on_click=prevImg, use_container_width=True)
with col2:
    st.button('下一张', on_click=nextImg, use_container_width=True)
