except Exception as e:
    st.error(f"Error type: {type(e)._name_}")
    st.error(f"Error details: {str(e)}")
    answer = "Please check the error shown above."
