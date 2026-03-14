let userId = null;

function login() {
    const username = document.getElementById('username').value;
    fetch('/api/users', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ username })
    })
    .then(response => response.json())
    .then(data => {
        if (data.user_id) {
            userId = data.user_id;
            document.getElementById('login').style.display = 'none';
            document.getElementById('chat').style.display = 'block';
            loadMessages();
        }
    });
}

function sendMessage() {
    const content = document.getElementById('message').value;
    fetch('/api/messages', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ user_id: userId, content })
    })
    .then(() => {
        document.getElementById('message').value = '';
        loadMessages();
    });
}

function loadMessages() {
    fetch(`/api/messages/${userId}`)
    .then(response => response.json())
    .then(messages => {
        const messagesDiv = document.getElementById('messages');
        messagesDiv.innerHTML = '';
        messages.forEach(msg => {
            const div = document.createElement('div');
            div.textContent = `${msg[1]}: ${msg[0]}`;
            messagesDiv.appendChild(div);
        });
    });
}