// const room_id= localStorage.getItem('roomid')
// console.log(room_id)

CheckLogin()

const room_id= localStorage.getItem('room_id')
if (!roomid){
    alert("No room is Selected")
    window.location.href='index.html';

}

async function LoadMessage(){
    try{

        const res = await fetch(`http://127.0.0.1:8000/getmessage/${room_id}/`,{
            credentials: "include"
        });
        if (!res.ok) return;

        const data = await res.json();
        let html = "";
        data.forEach(msg => {
            html += `<p><b>${msg.sender_username}</b> : ${msg.text}</p>`;
        });
        document.getElementById('message').innerHTML = html;
    }catch(error){

    }


}

async function PostMessage() {
    document.getElementById('messageform').addEventListener('text', async function(e){
            e.preventDefault();

            const room_id=document.getElementById('room_id').value;
            const text=document.getElementById('text').value;
            const csrftoken = getCookie('csrftoken')
            try{
                const response =await fetch('http://127.0.0.1:8000/sendmessage/',{
                    method:"POST",
                    credentials : "include",
                    headers: {
                    "Content-Type": "application/json",
                    "X-CSRFToken" :csrftoken
                    },
                    body : JSON.stringify({
                    "room_id" : messageform ,
                    "text" : text
                    })
                })
                const data = response.json();

    
    });
    
}



setInterval(LoadMessage , 2000)


    
