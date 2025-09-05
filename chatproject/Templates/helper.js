function getCookie(name){
    return document.cookie
    .split(';')
    .find(cookie => cookie.startsWith(name + '='))
    ?.split('=')[1] || null;
}

async function CheckLogin() {
    try{
        const res= await fetch("http://127.0.0.1.8000/checklogin/",{
            credentials : "include"
        })
        const data=await res.json()
        console.log(data)
        if(!data.Logged_in){
            window.location.href='login.html';
            alert("we are moving to next page")

        }

    }catch(error){
        return({"Error" : "there is error in frontend", error});


    }
}

CheckLogin()