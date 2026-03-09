import streamlit as st
import numpy as np
import pandas as pd
from PIL import Image

st.title('Streamlit 超入門')

st.write('Interactive Widgets')

left_column, right_column = st.columns(2)
button = left_column.button('右カラムに文字を表示')
if button:
    right_column.write('ここは右カラムです')

expander=st.expander('問い合わせ')
expander.write('問い合わせ内容を書く')
expander.write('問い合わせ内容を書く')
expander.write('問い合わせ内容を書く')
expander.write('問い合わせ内容を書く')

# text = st.text_input('あなたの趣味を教えて下さい。')
# 'あなたの趣味は:', text


# condition = st.slider('あなたの今の調子は？', 0, 100, 50)
# 'コンディション：', condition

# text = st.text_input('あなたの趣味を教えて下さい。')
# 'あなたの趣味は、', text, 'です。'

# if st.checkbox('Show Image'):
#     img = Image.open('sample.png')
#     st.image(img, caption='Apple', width="stretch")


