document.addEventListener(
    "DOMContentLoaded",
    () => {

        const loginForm =
            document.getElementById(
                "loginForm"
            );


        loginForm.addEventListener(
            "submit",
            async (event) => {

                event.preventDefault();


                const username =
                    document
                        .getElementById(
                            "username"
                        )
                        .value
                        .trim();


                const password =
                    document
                        .getElementById(
                            "password"
                        )
                        .value
                        .trim();


                const message =
                    document
                        .getElementById(
                            "message"
                        );


                message.textContent =
                    "";


                try {

                    const response =
                        await fetch(
                            "/auth/login",
                            {

                                method: "POST",

                                headers: {
                                    "Content-Type":
                                        "application/json"
                                },

                                body: JSON.stringify({

                                    username:
                                        username,

                                    password:
                                        password

                                })

                            }
                        );


                    const data =
                        await response.json();


                    if (response.ok) {


                        localStorage.setItem(
                            "access_token",
                            data.access_token
                        );


                        if (
                            data.refresh_token
                        ) {

                            localStorage.setItem(
                                "refresh_token",
                                data.refresh_token
                            );

                        }


                        message.textContent =
                            "Login successful!";

                        message.style.color =
                            "green";


                        setTimeout(
                            () => {

                                window.location.href =
                                    "/dashboard";

                            },
                            1000
                        );

                    }


                    else {

                        message.textContent =
                            data.detail ||
                            "Invalid username/email or password.";

                        message.style.color =
                            "red";

                    }

                }


                catch (error) {

                    console.error(
                        "Login Error:",
                        error
                    );


                    message.textContent =
                        "Unable to connect to the server.";

                    message.style.color =
                        "red";

                }

            }

        );

    }

);