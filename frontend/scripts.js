function getRecommendation() {
    let movie = document.getElementById("movie").value;
    fetch(`http://localhost:5000/recommend/${movie}`)
        .then(res => res.json())
        .then(data => {
            document.getElementById("result").innerText = JSON.stringify(data, null, 2);
        });
}
