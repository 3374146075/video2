import streamlit as st

st.set_page_config(page_title='视频播放器', page_icon='📹')

st.subheader('视频播放📹')
#视频地址
videos = [
    {
        "url": "https://upos-sz-estgcos.bilivideo.com/upgcxcode/57/78/33185007857/33185007857-1-192.mp4?e=ig8euxZM2rNcNbR17zdVhwdlhWRahwdVhoNvNC8BqJIzNbfq9rVEuxTEnE8L5F6VnEsSTx0vkX8fqJeYTj_lta53NCM=&oi=2018263300&gen=playurlv3&nbs=1&platform=html5&mid=0&deadline=1761303222&trid=08dc476c535f4bc089980727ed2dea9h&os=estgcos&og=cos&uipk=5&upsig=d14436323fb643edbf43e1ecc942953d&uparams=e,oi,gen,nbs,platform,mid,deadline,trid,os,og,uipk&bvc=vod&nettype=0&bw=941579&buvid=&build=0&dl=0&f=h_0_0&agrr=1&orderid=0,1",
        "title": "爱因斯坦吐槽流水线太快了📺",
        "episode": "标签：搞笑",
        "actor": "演员：爱因斯坦👓",
        
    },
    {
       "url": "https://upos-sz-estgoss.bilivideo.com/upgcxcode/53/14/32488161453/32488161453-1-192.mp4?e=ig8euxZM2rNcNbRVhwdVhwdlhWdVhwdVhoNvNC8BqJIzNbfq9rVEuxTEnE8L5F6VnEsSTx0vkX8fqJeYTj_lta53NCM=&deadline=1761303450&trid=b23c39182c4d4c9688c984c2d58ca8fh&mid=0&gen=playurlv3&os=estgoss&platform=html5&oi=2018263300&nbs=1&uipk=5&og=ali&upsig=5affa91ba3416ee059807848ac5f4e1a&uparams=e,deadline,trid,mid,gen,os,platform,oi,nbs,uipk,og&bvc=vod&nettype=0&bw=654592&agrr=1&buvid=&build=0&dl=0&f=h_0_0&orderid=0,1",
        "title": "00后是吃尽时代黑利的📺",
        "episode": "标签：00后",
       "actor": "演员：吴京",
    },
    {
       "url": "https://upos-sz-estgoss.bilivideo.com/upgcxcode/19/80/32811388019/32811388019-1-192.mp4?e=ig8euxZM2rNcNbRa7wdVhwdlhWuMhwdVhoNvNC8BqJIzNbfq9rVEuxTEnE8L5F6VnEsSTx0vkX8fqJeYTj_lta53NCM=&platform=html5&mid=0&deadline=1761303537&uipk=5&os=estgoss&og=ali&trid=8cb42a7b4be7413ead32d571fbf76beh&nbs=1&oi=2018263300&gen=playurlv3&upsig=1db3fbd56d5de903c5def08aaf16e756&uparams=e,platform,mid,deadline,uipk,os,og,trid,nbs,oi,gen&bvc=vod&nettype=0&bw=1414510&agrr=1&buvid=&build=0&dl=0&f=h_0_0&orderid=0,1",
        "title": "宿舍熬夜哥📺",
        "episode": "标签：鬼畜",
       "actor": "演员：乌萨奇",
    }
]

if 'ind' not in st.session_state:
    st.session_state['ind'] = 0

st.title(videos[st.session_state['ind']]['title'])#标题
st.subheader(videos[st.session_state['ind']]['episode'])#标签
st.subheader(videos[st.session_state['ind']]['actor'])#演员出演
st.video(videos[st.session_state['ind']]['url'])

def play(arg):
    #将传递过来的值，赋值给内存中的ind
    st.session_state['ind'] = int(arg)

for i in range(len(videos)):#for循环
    st.button('第' + str(i + 1) + '集', use_container_width=True, on_click=play, args=([i]))
