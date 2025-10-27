import streamlit as st
import pandas as pd
import numpy as np

st.subheader('星艺荟美食🍲地图📌')

data = {
    '门店': ['食来运转', '燕姐猪脚粉', '北海海螺', '南园小趣', '蓝师傅螺蛳粉'],
    '评分': [3.6, 4.3, 4.0, 4.2, 4.1],
    '价格': [12, 10, 45, 40, 10],
    '时间': [10.0, 12.0, 14.0, 16.0, 18.0],
    '食来运转': [3, 6, 0, 5, 6],
    '燕姐猪脚粉': [3, 6, 9, 5, 6],
    '北海海螺': [2, 5, 8, 10, 15],
    '南园小趣': [4, 5, 10, 12, 13],
    '蓝师傅螺蛳粉': [3, 6, 16, 12, 14],
    'latitude': [22.854570, 22.853408, 22.853477, 22.854318, 22.854481],
    'longitude': [108.222923, 108.222435, 108.224505, 108.222751, 108.222671]
}

df = pd.DataFrame(data)
index = pd.Series([1, 2, 3, 4, 5], name='序号')
df.index = index

st.subheader('门店评分⭐')
st.bar_chart(df, y='评分', x='门店')

st.subheader('不同门店的价格💴')
st.line_chart(df, y='价格', x='门店')

st.subheader('不同时间段人数👥')
df_time = df.set_index('时间')  
st.area_chart(df_time, y=['食来运转', '燕姐猪脚粉', '北海海螺', '南园小趣', '蓝师傅螺蛳粉'])

st.subheader('门店详情📍')
st.map(df[['latitude', 'longitude', '门店']])  
