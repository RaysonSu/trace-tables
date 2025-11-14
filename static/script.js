answers = {}

async function createTable() {
    const text = document.getElementById("code-input").value;
    const url = "/create";
    const response = await fetch(url, {
        "method": "POST",
        "body": text
    })

    const result = await response.text();
    document.getElementById("trace-table").style.display = "none";
    document.getElementById("trace-table").innerHTML = result;
    
    createQuiz(0.5);

    document.getElementById("trace-table").style.display = "block";
}

function createQuiz(p) { 
    const boxes = document.getElementById("trace-table").getElementsByTagName("td");

    let id = 0;
    for (const box of boxes) {
        if (box.innerText === "") continue;
        if (Math.random() > p) continue;

        box.id = `quiz-id-${id}`
        let ans = box.innerText;
        answers[box.id] = ans;
        box.innerHTML = `<input type="text" onchange="check('quiz-id-${id}', this.value)" class="text-center">`;
        id += 1;
    }
}

function check(id, ans) {
    const element = document.getElementById(id);
    if (ans == answers[id]) {
        element.classList.remove("bg-danger");
        element.classList.add("bg-success");
    } else {
        element.classList.remove("bg-success");
        element.classList.add("bg-danger");
    }
}

