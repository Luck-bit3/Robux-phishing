document.getElementById('robuxForm').addEventListener('submit', function(event) {
    event.preventDefault();
    const username = document.getElementById('username').value;
    const messageDiv = document.getElementById('message');

    if (username) {
        messageDiv.innerText = `Robux générés avec succès pour ${username}!`;
        messageDiv.style.color = 'green';
        // Ici, tu peux ajouter du code pour envoyer les données à ton serveur
    } else {
        messageDiv.innerText = 'Veuillez entrer un nom d’utilisateur valide.';
        messageDiv.style.color = 'red';
    }
});
