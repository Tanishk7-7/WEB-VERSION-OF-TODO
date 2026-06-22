import streamlit as st
import func as f


todos = f.get_todos()
st.set_page_config(layout='wide')

def add_todo():

    todo = st.session_state['new_todo'] + '\n'
    todos.append(todo)
    f.write_todos(todos)

    st.session_state['new_todo'] = ""

st.title("TODOS WEBAPP")
st.subheader('this is my app')
st.write('this is to improve')


for index, todo in enumerate(todos):
    checkbox_key = f"todo_{index}_{todo.strip()}"
    checkbox = st.checkbox(todo, key=checkbox_key)
    
    if checkbox:
        todos.pop(index)
        f.write_todos(todos)
        
        del st.session_state[checkbox_key]
        st.rerun()

st.text_input(label='Add a new todo:', placeholder='Add todos',
              on_change=add_todo, key='new_todo', label_visibility="collapsed")