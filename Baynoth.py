```html
<!DOCTYPE html>
<html lang="ar">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>لوحة تحكم الأدمن</title>

<style>

body{
    margin:0;
    padding:0;
    background:#0f172a;
    font-family:Tahome;
    direction:rtl;
    display:flex;
    justify-content:center;
    align-items:center;
    min-height:100vh;
}

.box{
    width:330px;
    background:#111827;
    border-radius:20px;
    padding:20px;
    box-shadow:0 0 20px black;
}

.title{
    text-align:center;
    color:white;
    font-size:24px;
    font-weight:bold;
    margin-bottom:20px;
}

button{
    width:100%;
    padding:14px;
    margin-top:12px;
    border:none;
    border-radius:14px;
    color:white;
    font-size:17px;
    cursor:pointer;
    transition:0.3s;
    font-weight:bold;
}

button:hover{
    transform:scale(1.04);
}

.open{
    background:linear-gradient(45deg,#9333ea,#c084fc);
}

.balance{
    background:linear-gradient(45deg,#16a34a,#4ade80);
}

.users{
    background:linear-gradient(45deg,#2563eb,#60a5fa);
}

.block{
    background:linear-gradient(45deg,#dc2626,#f87171);
}

.result{
    margin-top:20px;
    background:#1e293b;
    border-radius:15px;
    padding:15px;
    color:white;
    min-height:100px;
    overflow:auto;
}

.user-card{
    background:#0f172a;
    padding:12px;
    border-radius:12px;
    margin-top:10px;
    border:1px solid #334155;
}

</style>
</head>

<body>

<div class="box">

<div class="title">
لوحة تحكم الأدمن
</div>

<button class="open" onclick="createAccount()">
🎎 فتح حساب جديد
</button>

<button class="balance" onclick="addBalance()">
💰 زيادة رصيد
</button>

<button class="users" onclick="showUsers()">
📑 عرض المستخدمين
</button>

<button class="block" onclick="blockUser()">
🗑 حظر حساب معين
</button>

<div class="result" id="result">
أهلاً بك داخل لوحة التحكم
</div>

</div>

<script>

function randomAccount(){
    return Math.floor(1000000 + Math.random() * 9000000);
}

function randomBalance(){
    return Math.floor(Math.random() * 50000) + " جنيه";
}

function randomPassword(){
    return Math.floor(1000 + Math.random() * 9000);
}

function createAccount(){

let username = prompt("ادخل اسم المستخدم");

if(username == null || username == "") return;

let password = prompt("ادخل كلمة المرور");

if(password == null || password == "") return;

let account = randomAccount();

document.getElementById("result").innerHTML = `
<div class="user-card">
✅ تم إنشاء حساب بنجاح<br><br>

👤 اسم المستخدم : ${username}<br><br>

🔀 رقم الحساب : ${account}<br><br>

🔐 كلمة المرور : ${password}
</div>
`;

}

function addBalance(){

let account = prompt("ادخل رقم الحساب");

if(account == null || account == "") return;

let amount = prompt("ادخل المبلغ");

if(amount == null || amount == "") return;

document.getElementById("result").innerHTML = `
<div class="user-card">
✅ طلب ناجح<br><br>

💰 تم زيادة رصيد المستخدم بنجاح<br><br>

🔢 رقم الحساب : ${account}<br><br>

💵 المبلغ : ${amount}
</div>
`;

}

function showUsers(){

let names = [
"محمد","أحمد","علي","حسن","محمود",
"خالد","مصطفى","عبدالله","ياسر","وليد"
];

let html = "";

for(let i=0; i<8; i++){

html += `
<div class="user-card">

👤 اسم المستخدم : ${names[Math.floor(Math.random()*names.length)]}<br><br>

🔢 رقم الحساب : ${randomAccount()}<br><br>

🔐 كلمة المرور : ${randomPassword()}<br><br>

💰 الرصيد الحالي : ${randomBalance()}

</div>
`;

}

document.getElementById("result").innerHTML = html;

}

function blockUser(){

let id = prompt("ادخل رقم الحساب");

if(id == null || id == "") return;

document.getElementById("result").innerHTML = `
<div class="user-card">
🗑 تم حظر الحساب رقم : ${id}
</div>
`;

}

</script>

</body>
</html>
```
