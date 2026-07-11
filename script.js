function generatePassword(){

    fetch("/generate",{

        method:"POST",

        headers:{
            "Content-Type":"application/json"
        },

        body:JSON.stringify({

            length:document.getElementById("length").value,

            uppercase:document.getElementById("uppercase").checked,

            lowercase:document.getElementById("lowercase").checked,

            numbers:document.getElementById("numbers").checked,

            symbols:document.getElementById("symbols").checked

        })

    })

    .then(response=>response.json())

    .then(data=>{

        document.getElementById("password").value=data.password;

    });

}

function copyPassword(){

    let password=document.getElementById("password");

    password.select();

    document.execCommand("copy");

    alert("Password Copied!");
}