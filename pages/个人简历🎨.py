import streamlit as st
from PIL import Image
from datetime import datetime, timedelta
st.set_page_config(page_title='个人简介', page_icon='😀', layout="wide")#layout='wide',全屏显示

col1, col2 = st.columns([2, 2])#分裂，比例2比2
with col1:
    st.subheader("个人简介🎨")
    st.markdown('***')
    a = st.text_input('姓名', autocomplete='name')
    b = st.text_input('职位', autocomplete='name')
    c = st.text_input('电话', autocomplete='name')
    d = st.text_input('邮箱', autocomplete='name')
    date = st.date_input("出生日期", value=None)
    gender = st.radio("性别", ["男", "女", "其他"])#单选按钮
    def my_format_func(option):#定义函数my_foemat_func
        return f'{option}'
    education = st.selectbox('学历：', ['高中', '专科', '专科', '硕士', '博士'], format_func=my_format_func, index=2)
    if education == '高中':
        st.write('学历：**高中**')
    elif education == '专科':
        st.write('学历：**专科**')
    elif education == '本科':
        st.write('学历：**本科**')
    elif education == '硕士':
        pass
    def my_format_func(option):
        return f'{option}市'
    options_1 = st.multiselect('演奏乐器',['声乐', '吉他', '班卓琴', '钢琴', '尤克里里'])#下拉选项

    options_2 = st.multiselect('音乐类型',['流行', '乡村', '爵士', '摇滚'],['流行'])

    my_range = range(1, 40)#范围选择

    numbers = st.select_slider('工作经验', options=my_range, value=5)

    values = st.slider(
        '爱粉程度',
        5000, 50000, (25000, 7500))
    
    js = st.text_area(label='个人介绍：', placeholder='这人很神秘，没有留下什么介绍')
    
    w1 = st.time_input("每日最佳联系时间段")
    
    photo = st.file_uploader("上传照片", type=["png", "jpg", "jpeg"])#图片导入
    img = None
    if photo is not None:
        img = Image.open(photo)

        
with col2:
    st.subheader("简介实时预览")
    st.markdown('***')
    if img is not None:
        st.image(img)
    else:
        st.info("请上传照片后查看")
    c1, c2 = st.columns([5, 2])
    with c1:
        st.write('姓名：', a)
        st.write('职位：', b)
        st.write('电话：', c)
        st.write('邮箱：', d)
        st.write("出生日期：", date)
        st.write("每日最佳联系时间段:", w1)
        st.write(f'工作经验：{numbers}年')
    with c2:
        st.write("性别：", gender)
        st.write("学历：", education)
        s = ''
        for yuyan in options_1:#数组转化
            s = s + yuyan + ','
            
        st.write('演奏乐器:', s)
        a = ''
        for jineng in options_2:
            a = a + jineng + ','
        st.write('音乐类型:', a)
        st.write('爱粉程度：', values)
        
    st.markdown('***')
    st.write('个人介绍', js)
