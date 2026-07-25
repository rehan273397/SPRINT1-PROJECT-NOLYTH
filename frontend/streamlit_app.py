import requests

import streamlit as st


API_URL = "http://127.0.0.1:8000"


st.set_page_config(

    page_title="Task Manager",

    page_icon="✅",

    layout="centered"

)


if "token" not in st.session_state:

    st.session_state.token = None


if "username" not in st.session_state:

    st.session_state.username = None


def get_headers():

    return {

        "Authorization": (

            "Bearer "

            + st.session_state.token

        )

    }


def show_login():

    st.title("Task Manager")


    st.subheader("Login")


    username = st.text_input(
        "Username"
    )


    password = st.text_input(

        "Password",

        type="password"

    )


    if st.button(

        "Login",

        use_container_width=True

    ):

        response = requests.post(

            f"{API_URL}/login",

            json={

                "username": username,

                "password": password

            }

        )


        if response.status_code == 200:

            data = response.json()


            st.session_state.token = (

                data["access_token"]

            )


            st.session_state.username = username


            st.success(
                "Login successful!"
            )


            st.rerun()


        else:

            st.error(

                response.json().get(

                    "detail",

                    "Login failed"

                )

            )
def show_register():

    st.title("Task Manager")

    st.subheader("Create an account")

    username = st.text_input(
        "New username"
    )

    password = st.text_input(
        "New password",
        type="password"
    )

    if st.button(
        "Register",
        use_container_width=True
    ):

        response = requests.post(
            f"{API_URL}/register",
            json={
                "username": username,
                "password": password
            }
        )

        if response.status_code == 200:

            st.success(
                "Account created! You can now log in."
            )

        else:

            try:

                error_data = response.json()

                st.error(
                    error_data.get(
                        "detail",
                        "Registration failed"
                    )
                )

            except requests.exceptions.JSONDecodeError:

                st.error(
                    f"Registration failed. "
                    f"Backend returned status code: {response.status_code}"
                )

                st.code(response.text)
                



def create_task():

    st.subheader("Create a new task")


    title = st.text_input(

        "Task title"

    )


    description = st.text_area(

        "Description"

    )


    if st.button(

        "Add Task",

        use_container_width=True

    ):

        if title.strip() == "":

            st.warning(

                "Task title cannot be empty."

            )

            return


        response = requests.post(

            f"{API_URL}/tasks",

            json={

                "title": title,

                "description": description

            },

            headers=get_headers()

        )


        if response.status_code == 200:

            st.success(

                "Task created!"

            )

            st.rerun()


        else:

            st.error(

                "Could not create task."

            )


def show_tasks():

    st.subheader("Your Tasks")


    response = requests.get(

        f"{API_URL}/tasks",

        headers=get_headers()

    )


    if response.status_code != 200:

        st.error(

            "Could not load tasks."

        )

        return


    tasks = response.json()


    if len(tasks) == 0:

        st.info(

            "You do not have any tasks yet."

        )

        return


    for task in tasks:

        with st.container(
            border=True
        ):

            st.write(

                f"### {task['title']}"

            )


            st.write(

                task["description"]

            )


            status = (

                "Completed"

                if task["completed"]

                else "Not completed"

            )


            st.write(

                f"Status: {status}"

            )


            col1, col2 = st.columns(2)


            with col1:

                if not task["completed"]:

                    if st.button(

                        "Mark Complete",

                        key=(

                            "complete_"

                            + str(task["id"])

                        )

                    ):

                        update_response = (

                            requests.put(

                                f"{API_URL}/tasks/"

                                f"{task['id']}",

                                json={

                                    "title": task[
                                        "title"
                                    ],

                                    "description": task[
                                        "description"
                                    ],

                                    "completed": True

                                },

                                headers=get_headers()

                            )

                        )


                        if (

                            update_response.status_code

                            == 200

                        ):

                            st.rerun()


            with col2:

                if st.button(

                    "Delete",

                    key=(

                        "delete_"

                        + str(task["id"])

                    )

                ):

                    delete_response = (

                        requests.delete(

                            f"{API_URL}/tasks/"

                            f"{task['id']}",

                            headers=get_headers()

                        )

                    )


                    if (

                        delete_response.status_code

                        == 200

                    ):

                        st.rerun()


def show_dashboard():

    st.title(

        "Task Manager Dashboard"

    )


    st.write(

        f"Logged in as: "

        f"**{st.session_state.username}**"

    )


    if st.button(

        "Logout",

        use_container_width=True

    ):

        st.session_state.token = None

        st.session_state.username = None

        st.rerun()


    st.divider()


    create_task()


    st.divider()


    show_tasks()


if st.session_state.token is None:

    login_tab, register_tab = st.tabs(

        [

            "Login",

            "Register"

        ]

    )


    with login_tab:

        show_login()


    with register_tab:

        show_register()


else:

    show_dashboard()