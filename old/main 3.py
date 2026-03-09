import streamlit as st
import numpy as np
import pandas as pd
from PIL import Image

st.title('Streamlit 超入門')

st.write('Interactive Widgets')



text = st.text_input('あなたの趣味を教えて下さい。')
'あなたの趣味は:', text


condition = st.slider('あなたの今の調子は？', 0, 100, 50)
'コンディション：', condition

# text = st.text_input('あなたの趣味を教えて下さい。')
# 'あなたの趣味は、', text, 'です。'

# if st.checkbox('Show Image'):
#     img = Image.open('sample.png')
#     st.image(img, caption='Apple', width="stretch")


