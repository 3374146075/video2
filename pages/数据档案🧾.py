import streamlit as st

import pandas as pd



st.title("人物传⭐")#展示元素

st.text("火影忍者")# 创建一个文本

st.markdown('***')# 分割线

st.markdown("#### 对象🧑：漩涡鸣人")# 四级标题



st.markdown('''#### 身份🪪：:green[第七代火影🔥]|第三任九尾人柱力🦊|阿修罗的查克拉转世者☀''')

st.markdown('#### 所属🏠：火之国·木叶隐村🔥')

st.markdown('#### 星座⭐：天秤座♎')

st.markdown('***')

st.subheader('目前情况')

st.metric(label="被封印", value="", delta="")



st.subheader('个人素质')

#  用dataframe制作表格，定义列布局，分成3列

c1, c2, c3 = st.columns(3)

c1.metric(label="战力", value="90%", delta="-10%")

c2.metric(label="速度", value="80%", delta="-5%")

c3.metric(label="查克拉", value="50%", delta="-50")

st.markdown('***')



st.header("忍者八项基础数据")

# 定义数据,以便创建数据框

data = {

    '临之书':[4, 3, 2, 2, 4],

    '斗之书':[6, 4, 2, 3, 6],

    '者之书':[8, 7, 4, 6, 7],

}

# 定义数据框所用的索引

index = pd.Series(['忍术', '体术', '幻术', '智慧', '力量'], name='设定集')

# 根据上面创建的data和index，创建数据框

df = pd.DataFrame(data, index=index)

st.dataframe(df)

st.markdown('***')

st.subheader('Python代码成果')

python_code = '''

st.title("人物传⭐")

st.markdown('***')

st.markdown("#### 对象🧑：漩涡鸣人")





'''



st.code(python_code, language=None)
