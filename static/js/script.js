const API_URL = "/todo/";

const token = localStorage.getItem("access_token");





// ================================
// CHECK LOGIN
// ================================

if (!token) {

    window.location.href = "/login";

}



// ================================
// COMMON HEADERS
// ================================

function authHeaders() {

    return {

        "Authorization": `Bearer ${token}`

    };

}



function jsonHeaders() {

    return {

        "Content-Type": "application/json",

        "Authorization": `Bearer ${token}`

    };

}



// ================================
// LOAD TASKS
// ================================

async function loadTasks() {


    try {


        const response =
            await fetch(API_URL, {

                method: "GET",

                headers: authHeaders()

            });



        if (response.status === 401) {

            logout();

            return;

        }



        if (!response.ok) {

            alert("Failed to load tasks.");

            return;

        }



        const tasks =
            await response.json();



        const pendingTable =
            document.getElementById(
                "pendingTasks"
            );


        const completedTable =
            document.getElementById(
                "completedTasks"
            );



        pendingTable.innerHTML = "";

        completedTable.innerHTML = "";



        tasks.forEach(task => {



            const row = `

            <tr>

                <td>${task.id}</td>


                <td>
                    ${task.task_name}
                </td>


                <td>
                    ${task.description || "-"}
                </td>


                <td>
                    ${task.time_limit ?? "-"}
                </td>


                <td>
                    ${task.status}
                </td>


                <td>


                    <button 
                    class="action-btn"
                    onclick="editTask(${task.id})">

                    <i class="fa-solid fa-pen"></i>

                    </button>



                    <button 
                    class="action-btn"
                    onclick="deleteTask(${task.id})">

                    <i class="fa-solid fa-trash"></i>

                    </button>


                </td>


            </tr>

            `;



            if (task.status === "Done") {


                completedTable.innerHTML += row;


            } 
            else {


                pendingTable.innerHTML += row;


            }



        });



    }

    catch(error) {


        console.error(error);

        alert(
            "Server connection failed."
        );


    }



}






// ================================
// CREATE TASK
// ================================


async function createTask() {


    try {


        const time =
            document.getElementById(
                "time_limit"
            ).value;



        const task = {


            task_name:
                document.getElementById(
                    "task_name"
                ).value.trim(),



            description:
                document.getElementById(
                    "description"
                ).value.trim(),



            time_limit:
                time
                ? Number(time)
                : null,



            status:
                document.getElementById(
                    "status"
                ).value



        };




        if(
            !task.task_name ||
            !task.status
        ) {


            alert(
                "Task name and status required."
            );

            return;


        }




        const response =
            await fetch(
                API_URL,
                {

                    method:"POST",

                    headers:
                        jsonHeaders(),


                    body:
                        JSON.stringify(task)

                });



        if(response.ok) {


            alert(
                "Task created successfully"
            );


            clearForm();

            loadTasks();


        }

        else {


            const error =
                await response.json();


            alert(
                error.detail ||
                "Create failed"
            );


        }



    }

    catch(error) {


        console.error(error);


    }



}






// ================================
// EDIT TASK
// ================================


async function editTask(id) {


    try {


        const response =
            await fetch(
                `${API_URL}${id}`,
                {

                    headers:
                        authHeaders()

                });



        if(!response.ok){

            alert(
                "Unable to fetch task"
            );

            return;

        }



        const task =
            await response.json();




        document.getElementById(
            "task_id"
        ).value =
            task.id;



        document.getElementById(
            "task_name"
        ).value =
            task.task_name;



        document.getElementById(
            "description"
        ).value =
            task.description || "";



        document.getElementById(
            "time_limit"
        ).value =
            task.time_limit || "";



        document.getElementById(
            "status"
        ).value =
            task.status;



    }

    catch(error){

        console.error(error);

    }



}







// ================================
// UPDATE TASK
// ================================


async function updateTask() {


    const id =
        document.getElementById(
            "task_id"
        ).value;



    if(!id){


        alert(
            "Select task first"
        );

        return;


    }



    const time =
        document.getElementById(
            "time_limit"
        ).value;



    const task = {


        task_name:
            document.getElementById(
                "task_name"
            ).value,



        description:
            document.getElementById(
                "description"
            ).value,



        time_limit:
            time
            ? Number(time)
            : null,



        status:
            document.getElementById(
                "status"
            ).value



    };



    const response =
        await fetch(
            `${API_URL}${id}`,
            {


                method:"PUT",


                headers:
                    jsonHeaders(),


                body:
                    JSON.stringify(task)



            });



    if(response.ok){


        alert(
            "Updated successfully"
        );


        clearForm();

        loadTasks();


    }

    else{


        alert(
            "Update failed"
        );


    }


}







// ================================
// DELETE TASK
// ================================


async function deleteTask(id){


    if(
        !confirm(
            "Delete this task?"
        )
    )
    return;




    const response =
        await fetch(
            `${API_URL}${id}`,
            {


                method:"DELETE",


                headers:
                    authHeaders()


            });



    if(response.ok){


        loadTasks();


    }

    else{


        alert(
            "Delete failed"
        );


    }



}







// ================================
// DELETE ALL
// ================================


async function deleteAllTasks(){


    if(
        !confirm(
            "Delete all tasks?"
        )
    )
    return;



    const response =
        await fetch(
            API_URL,
            {

                headers:
                    authHeaders()

            });



    const tasks =
        await response.json();



    for(
        let task of tasks
    ){


        await fetch(
            `${API_URL}${task.id}`,
            {


                method:"DELETE",


                headers:
                    authHeaders()



            });



    }



    loadTasks();


}








// ================================
// MARK ALL DONE
// ================================


async function markAllDone(){


    const response =
        await fetch(
            API_URL,
            {

                headers:
                    authHeaders()

            });



    const tasks =
        await response.json();




    for(
        let task of tasks
    ){



        await fetch(
            `${API_URL}${task.id}`,
            {


                method:"PUT",


                headers:
                    jsonHeaders(),



                body:
                JSON.stringify({

                    task_name:
                        task.task_name,


                    description:
                        task.description,


                    time_limit:
                        task.time_limit,


                    status:
                        "Done"


                })



            });



    }



    loadTasks();


}







// ================================
// CLEAR FORM
// ================================


function clearForm(){


    document.getElementById(
        "task_id"
    ).value="";


    document.getElementById(
        "task_name"
    ).value="";


    document.getElementById(
        "description"
    ).value="";


    document.getElementById(
        "time_limit"
    ).value="";


    document.getElementById(
        "status"
    ).value="";


}








// ================================
// LOGOUT
// ================================


function logout(){


    localStorage.removeItem(
        "access_token"
    );


    localStorage.removeItem(
        "refresh_token"
    );


    window.location.href =
        "/login";


}







// ================================
// START
// ================================


window.onload = function(){

    loadTasks();

};