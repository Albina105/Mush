import streamlit as st
import requests

api_url = "http://127.0.0.1:8000/predict"

st.title("Прогноз гриба (ядовитый / съедобный)")

cap_shape = st.selectbox('cap_shape: ', ['b','c','x','f','k','s'])
cap_surface = st.selectbox('cap_surface: ', ['f','g','y','s'])
cap_color = st.selectbox('cap_color: ', ['n','b','c','g','r','p','u','e','w','y'])
bruises = st.selectbox('bruises: ', ['t','f'])
odor = st.selectbox('odor: ', ['a','l','c','y','f','m','n','p','s'])
gill_attachment = st.selectbox('gill_attachment: ', ['a','d','f','n'])
gill_spacing = st.selectbox('gill_spacing: ', ['c','w','d'])
gill_size = st.selectbox('gill_size: ', ['b','n'])
gill_color = st.selectbox('gill_color: ', ['k','n','b','h','g','r','o','p','u','e','w','y'])
stalk_shape = st.selectbox('stalk_shape: ', ['e','t'])
stalk_root = st.selectbox('stalk_root: ', ['b','c','u','e','z','r'])
stalk_surface_above_ring = st.selectbox('stalk_surface_above_ring: ', ['f','y','k','s'])
stalk_surface_below_ring = st.selectbox('stalk_surface_below_ring: ', ['f','y','k','s'])
stalk_color_above_ring = st.selectbox('stalk_color_above_ring: ', ['n','b','c','g','o','p','e','w','y'])
stalk_color_below_ring = st.selectbox('stalk_color_below_ring: ', ['n','b','c','g','o','p','e','w','y'])
veil_type = st.selectbox('veil_type: ', ['p','u'])
veil_color = st.selectbox('veil_color: ', ['n','o','w','y'])
ring_number = st.selectbox('ring_number: ', ['n','o','t'])
ring_type = st.selectbox('ring_type: ', ['c','e','f','l','n','p','s','z'])
spore_print_color = st.selectbox('spore_print_color: ', ['k','n','b','h','r','o','u','w','y'])
population = st.selectbox('population: ', ['a','c','n','s','v','y'])
habitat = st.selectbox('habitat: ', ['g','l','m','p','u','w','d'])


mushroom_data = {
    "cap_shape": cap_shape,
    "cap_surface": cap_surface,
    "cap_color": cap_color,
    "bruises": bruises,
    "odor": odor,
    "gill_attachment": gill_attachment,
    "gill_spacing": gill_spacing,
    "gill_size": gill_size,
    "gill_color": gill_color,
    "stalk_shape": stalk_shape,
    "stalk_root": stalk_root,
    "stalk_surface_above_ring": stalk_surface_above_ring,
    "stalk_surface_below_ring": stalk_surface_below_ring,
    "stalk_color_above_ring": stalk_color_above_ring,
    "stalk_color_below_ring": stalk_color_below_ring,
    "veil_type": veil_type,
    "veil_color": veil_color,
    "ring_number": ring_number,
    "ring_type": ring_type,
    "spore_print_color": spore_print_color,
    "population": population,
    "habitat": habitat
}

if st.button('Проверка'):
    try:
        answer = requests.post(api_url, json=mushroom_data, timeout=10)
        if answer.status_code == 200:
            result = answer.json()
            st.success(f'Ядовитый: {result.get("poisonous")}')
        else:
            st.error(f'Ошибка: {answer.status_code}')
    except requests.exceptions.RequestException:
        st.error('Не удалось подключиться к API')